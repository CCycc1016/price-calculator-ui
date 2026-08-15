# app.py
from flask import Flask, request, jsonify, render_template
from calculator import compute

app = Flask(__name__)

@app.route('/')
def index():
    # 返回前端页面
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    try:
        # 获取前端传来的 JSON 数据
        input_data = request.json
        # 调用公式引擎
        output_data = compute(input_data)
        # 返回成功结果
        return jsonify({"success": True, "data": output_data})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)