from flask import Flask, request, render_template_string
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
app=Flask(__name__)
SKILLS=['python','java','javascript','typescript','react','next.js','node','fastapi','flask','sql','mongodb','docker','aws','machine learning','tensorflow','pytorch','nlp','git','rest api']
def skills(text):
 t=text.lower(); return [s for s in SKILLS if s in t]
def analyze(resume,jd):
 rs,js=set(skills(resume)),set(skills(jd)); missing=sorted(js-rs)
 v=TfidfVectorizer(stop_words='english').fit_transform([resume,jd])
 sim=float(cosine_similarity(v[0],v[1])[0][0])*100
 return {'score':round(sim,1),'resume_skills':sorted(rs),'job_skills':sorted(js),'missing':missing,'roadmap':[f'Build a mini-project using {x}' for x in missing[:5]]}
HTML='''<!doctype html><title>SkillGap AI</title><style>body{font:16px system-ui;max-width:900px;margin:40px auto;padding:20px;background:#f5f7fb}textarea{width:100%;height:150px;margin:8px 0}button{padding:12px 18px}.card{background:white;padding:20px;border-radius:14px;margin-top:18px}</style><h1>SkillGap AI</h1><p>Resume ↔ job-description matching with explainable skill gaps.</p><form method=post><textarea name=resume placeholder="Paste resume" required></textarea><textarea name=jd placeholder="Paste job description" required></textarea><button>Analyze match</button></form>{% if x %}<div class=card><h2>{{x.score}}% textual match</h2><b>Detected resume skills:</b> {{x.resume_skills|join(', ') or 'None'}}<p><b>Missing:</b> {{x.missing|join(', ') or 'No detected gaps'}}</p><h3>Suggested roadmap</h3><ul>{% for i in x.roadmap %}<li>{{i}}</li>{% endfor %}</ul></div>{% endif %}'''
@app.route('/',methods=['GET','POST'])
def home():
 x=analyze(request.form['resume'],request.form['jd']) if request.method=='POST' else None
 return render_template_string(HTML,x=x)
if __name__=='__main__': app.run(debug=True)
