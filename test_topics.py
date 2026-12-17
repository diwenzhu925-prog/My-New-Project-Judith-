import unittest
from src.topics import classify
from app import app


class TopicTests(unittest.TestCase):
    def test_rules(self):
        for text, expected in [
            ('外交部长出席峰会', '时政与国际'), ('经济增长', '经济与金融'),
            ('ＡＩ技术', '科技与科学'), ('高考报名', '社会与民生'),
            ('电影票房', '文化与娱乐'), ('2027nba赛程', '体育竞技'),
            ('游戏玩家', '游戏与网络文化'), ('台风预报', '气象与环境'),
            ('芯片芯片出口', '待复核'), ('rain', '其他')]:
            with self.subTest(text=text):
                self.assertEqual(classify(text)['topic'], expected)
        self.assertEqual(classify('养老金')['matches'], {'社会与民生':['养老金']})

    def test_custom_api(self):
        client = app.test_client()
        with client.get('/static/topics.js') as response:
            self.assertEqual(response.status_code, 200)
        data = client.post('/api/custom',json={'text':'芯片出口\n高考报名\n足球世界杯'}).get_json()
        self.assertEqual([r['topic'] for r in data['titles']], ['待复核','社会与民生','体育竞技'])
        self.assertEqual(data['titles'][0]['matches']['科技与科学'], ['芯片'])

    def test_sample_corrections(self):
        self.assertEqual(classify('悟空【AI全民制作人】')['topic'], '其他')
        self.assertEqual(classify('人民币上的人物是谁')['topic'], '待复核')
        client = app.test_client()
        first = client.get('/api/generate?sample=1').get_json()
        second = client.get('/api/generate?sample=1').get_json()
        self.assertEqual(first['dataset'], second['dataset'])
        self.assertNotEqual(first['batch'], second['batch'])
        rows = first['titles']
        self.assertEqual(sum(r['topic']=='待复核' for r in rows),5)
        self.assertEqual(sum(r['topic']=='其他' for r in rows),15)
