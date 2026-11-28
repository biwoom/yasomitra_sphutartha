from pathlib import Path
import sys
import unittest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_document import build

class BuildDocumentTests(unittest.TestCase):
    def setUp(self):
        self.source=[{'id':'IV-01-001','verse_context':'IV.1','sanskrit':'na nityaṃ bhavati.'}]
        self.translation=[{'id':'IV-01-001','title':'검증용 단위','speaker':'익명 문답','translation':'상주하지 않는다.','note':'검증용 각주.'}]
        self.metadata={k:'검증용 표제' for k in ['title','subtitle','chapter_label','source_citation','method_note']}

    def test_original_and_korean_negations_survive_rendering(self):
        text,toc,report=build(self.source,self.translation,self.metadata)
        self.assertIn('```original\nna nityaṃ bhavati.\n```',text)
        self.assertIn('상주하지 않는다.',text)
        self.assertNotIn('## 상세목차',text)
        self.assertEqual(toc[0]['units'][0]['id'],'IV-01-001')
        self.assertFalse(report['semantic_review_performed_by_this_script'])

    def test_missing_unit_is_rejected(self):
        with self.assertRaisesRegex(ValueError,'ID mismatch'):
            build(self.source,[],self.metadata)

    def test_duplicate_translation_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError,'Duplicate translation'):
            build(self.source,self.translation*2,self.metadata)

if __name__=='__main__':unittest.main()
