import unittest
from unittest.mock import patch
from app import app
from src.analysis import analyze


class ReportTest(unittest.TestCase):
    def test_report(self):
        client = app.test_client()
        base = client.get('/api/generate?sample=1').get_json()
        items = base['titles']
        self.assertEqual(len(items), 60)
        unique = list(dict.fromkeys(i['title'] for i in items))
        self.assertEqual(len(unique), 57)
        self.assertEqual([analyze(unique)[w] for w in ['特朗普','美国','中国','芯片']], [8,4,4,1])
        self.assertEqual(analyze(['中美元首'])['中美元首'], 1)
        expected = {'':[10,5,5,2,2,2], '百度':[20,9,7,2,2,6],
                    '微博':[12,7,9,2,2,2], 'B站':[10,5,5,6,2,2],
                    '头条':[18,9,9,2,6,2]}
        for source, scores in expected.items():
            counts = analyze(items, {source:3})
            self.assertEqual([counts[w] for w in ['特朗普','美国','中国','AI','平稳','晚宴']], scores)
            data = client.get('/api/generate',query_string=dict(batch=base['batch'],top=source)).get_json()
            self.assertEqual(data['titles'],items)
            self.assertEqual(data['top10'],[dict(word=w,count=n) for w,n in counts.most_common(10)])

    def test_custom(self):
        client = app.test_client()
        self.assertEqual(client.post('/api/custom',json={'text':'123'}).status_code,400)
        data = client.post('/api/custom',json={'text':'中文测试\n中文测试'}).get_json()
        self.assertEqual(data['mode'],'custom')
        self.assertEqual(data['top10'][0]['count'],2)

    @patch('src.spider.SOURCES', [])
    def test_fallback(self):
        data = app.test_client().get('/api/generate').get_json()
        self.assertFalse(data['is_real'])
        self.assertEqual(data['titles'][0]['source'],'示例')
