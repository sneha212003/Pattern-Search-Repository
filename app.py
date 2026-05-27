from flask import Flask, render_template, request
import time

app = Flask(__name__)

def function1(txt, pat, m, n):
    for i in range(m - n + 1):
        if txt[i:n+i] == pat:
            return i
    return -1

@app.route('/', methods=['GET', 'POST'])
def home():
    result = None
    execution_time = None
    txt_length = None
    pat_length = None

    if request.method == 'POST':
        txt = request.form['text']
        pat = request.form['pattern']

        stime = time.time()

        result = function1(txt, pat, len(txt), len(pat))

        etime = time.time()

        execution_time = etime - stime
        txt_length = len(txt)
        pat_length = len(pat)

    return render_template(
        'index.html',
        result=result,
        execution_time=execution_time,
        txt_length=txt_length,
        pat_length=pat_length
    )

if __name__ == '__main__':
    app.run(debug=True)