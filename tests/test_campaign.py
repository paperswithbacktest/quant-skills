import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from benchmarks.campaign import prepare, run


class CampaignTest(unittest.TestCase):
    def test_isolated_staging_and_resume(self):
        with TemporaryDirectory() as temp:
            root=Path(temp)
            papers=root/"papers"
            papers.mkdir()
            subprocess.run(["git","init","-q",str(papers)],check=True)
            folder=papers/"published"/"one"
            folder.mkdir(parents=True)
            (folder/"paper.pdf").write_bytes(b"%PDF-1.4\nsynthetic fixture")
            (folder/"strategy.py").write_text("PRIVATE REFERENCE")
            subprocess.run(["git","-C",str(papers),"add","."],check=True)
            subprocess.run(["git","-C",str(papers),"-c","user.name=Test","-c","user.email=test@example.com",
                            "commit","-qm","fixture"],check=True)
            rev=subprocess.check_output(["git","-C",str(papers),"rev-parse","HEAD"],text=True).strip()
            manifest={"papers_revision":rev,"tasks":[{"task_id":"paper-01",
                "path":"published/one","source":"paper.pdf","reference":"strategy.py"}]}
            config={"models":["model"],"conditions":["baseline","skills"],"repeats":2,
                    "seed":42,"timeout_seconds":5,"token_budget":1000,
                    "model_revisions":{"model":"fixture-model"},
                    "condition_revisions":{"baseline":"none","skills":"fixture-commit"}}
            out=root/"campaign"
            self.assertEqual(prepare(manifest,papers,out,config),4)
            self.assertEqual(sorted(p.name for p in (out/"inputs"/"paper-01").iterdir()),
                             ["paper.pdf","prompt.txt"])
            adapter=root/"adapter.py"
            adapter.write_text("import json,sys,pathlib\n"
                "r=json.load(sys.stdin)\n"
                "p=pathlib.Path(r['input_directory'])\n"
                "assert sorted(x.name for x in p.iterdir())==['paper.pdf','prompt.txt']\n"
                "assert 'reference' not in r and 'papers_revision' not in r\n"
                "(pathlib.Path(r['output_directory'])/'result.txt').write_text('fixture only')\n"
                "(p/'paper.pdf').write_bytes(b'changed')\n"
                "print(json.dumps({'status':'completed','tokens':10}))\n")
            self.assertEqual(run(out,[sys.executable,str(adapter)],limit=2),2)
            self.assertEqual(run(out,[sys.executable,str(adapter)]),2)
            self.assertEqual(run(out,[sys.executable,str(adapter)]),0)
            rows=[json.loads(p.read_text()) for p in (out/"raw").glob("*.json")]
            self.assertEqual(len(rows),4)
            self.assertTrue(all(r["status"]=="completed" and r["tokens"]==10 for r in rows))
            self.assertTrue((out/"inputs"/"paper-01"/"paper.pdf").read_bytes().startswith(b"%PDF-"))
            with self.assertRaises(FileExistsError):
                prepare(manifest,papers,out,config)
            (folder/"paper.pdf").write_text("version https://git-lfs.github.com/spec/v1")
            with self.assertRaises(ValueError):
                prepare(manifest,papers,root/"bad",config)
