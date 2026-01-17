from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# 首页
@app.route("/")
def home():
    return render_template('index.html', now=datetime.now())

# 关于页面
@app.route("/about")
def about():
    return render_template('about.html', title="关于我")

# 文章列表页
@app.route("/articles")
def articles():
    # 暂时用模拟数据
    sample_articles = [
        {"id": 1, "title": "学习Flask的第一天", "date": "2025-01-10"},
        {"id": 2, "title": "GitHub使用心得", "date": "2025-01-12"},
        {"id": 3, "title": "Python虚拟环境配置", "date": "2025-01-15"},
    ]
    return render_template('articles.html', articles=sample_articles)

# 添加一个简单的API接口
@app.route("/api/status")
def api_status():
    return {
        "status": "running",
        "service": "my-blog",
        "version": "1.0.0",
        "timestamp": datetime.now().isoformat()
    }

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)