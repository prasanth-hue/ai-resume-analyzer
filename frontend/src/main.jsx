import React, { useState } from 'react'
import { createRoot } from 'react-dom/client'
import './style.css'
function App(){
  const [resume,setResume]=useState(''); const [jd,setJd]=useState(''); const [file,setFile]=useState(null); const [out,setOut]=useState(null); const [err,setErr]=useState('')
  async function run(){
    setErr(''); setOut(null)
    try{
      let res
      if(file){ const f=new FormData(); f.append('file',file); f.append('job_description',jd); res=await fetch('http://localhost:8000/analyze-file',{method:'POST',body:f}) }
      else res=await fetch('http://localhost:8000/analyze',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({resume_text:resume,job_description:jd})})
      if(!res.ok) throw new Error('Backend error')
      setOut(await res.json())
    }catch(e){ setErr('Could not reach backend. Start FastAPI on port 8000 first.') }
  }
  return <main>
    <h1>AI Resume Analyzer</h1><p>Paste your resume or upload a PDF, add a job description, and see your skill match.</p>
    <label>Upload resume PDF/TXT<input type="file" accept=".pdf,.txt" onChange={e=>setFile(e.target.files[0])}/></label>
    <textarea placeholder="…or paste resume text" value={resume} onChange={e=>setResume(e.target.value)}/>
    <textarea placeholder="Paste job description" value={jd} onChange={e=>setJd(e.target.value)}/>
    <button onClick={run}>Analyze Match</button>{err&&<p className="err">{err}</p>}
    {out&&<section><h2>{out.match_score}% match</h2>
      <p><b>Matched:</b> {out.matched_skills.join(', ')||'None'}</p>
      <p><b>Missing:</b> {out.missing_skills.join(', ')||'None'}</p>
      <p><b>Extra strengths:</b> {out.extra_skills.join(', ')||'None'}</p>
      <ul>{out.suggestions.map(s=><li key={s}>{s}</li>)}</ul></section>}
  </main>
}
createRoot(document.getElementById('root')).render(<App/>)
