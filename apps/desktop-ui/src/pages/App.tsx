import React, { useMemo, useState } from 'react'

const API = 'http://127.0.0.1:5273'

type TaskSpec = {
  goal: string
  constraints?: Record<string, any>
  tools_allowed?: string[]
  success_criteria?: string[]
  policy_mode?: 'strict' | 'standard' | 'permissive'
}

export default function App() {
  const [goal, setGoal] = useState('Research topic X on the web, create a Notion brief, save a note to Obsidian, and scaffold a repo.')
  const [plan, setPlan] = useState<any[]>([])
  const [notes, setNotes] = useState<string[]>([])
  const [exec, setExec] = useState<any>(null)

  async function createPlan() {
    const payload: TaskSpec = {
      goal,
      tools_allowed: ['playwright', 'notion', 'obsidian', 'vscode'],
      policy_mode: 'standard',
      success_criteria: ['Brief exists', 'Repo scaffolded']
    }
    const res = await fetch(`${API}/plan`, { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(payload) })
    const data = await res.json()
    setPlan(data.plan || [])
  }

  async function simulatePlan() {
    const res = await fetch(`${API}/simulate`, { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(plan) })
    const data = await res.json()
    setNotes(data.notes || [])
  }

  async function executePlan() {
    const res = await fetch(`${API}/execute`, { method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(plan) })
    const data = await res.json()
    setExec(data)
  }

  return (
    <div style={{padding: 24, fontFamily: 'system-ui, Segoe UI, Roboto'}}>
      <h1>AI Automation Assistant</h1>
      <section style={{marginTop: 16}}>
        <h2>New Task</h2>
        <textarea style={{width:'100%', minHeight: 90}} value={goal} onChange={e=>setGoal(e.target.value)} />
        <div style={{display:'flex', gap: 8, marginTop: 8}}>
          <button onClick={createPlan}>Plan</button>
          <button onClick={simulatePlan} disabled={!plan.length}>Simulate</button>
          <button onClick={executePlan} disabled={!plan.length}>Execute</button>
        </div>
      </section>

      <section style={{marginTop: 24}}>
        <h2>Plan</h2>
        <pre style={{background:'#f3f3f3', padding:12, borderRadius:8}}>{JSON.stringify(plan, null, 2)}</pre>
      </section>

      <section style={{marginTop: 24}}>
        <h2>Simulation Notes</h2>
        <pre style={{background:'#f3f3f3', padding:12, borderRadius:8}}>{JSON.stringify(notes, null, 2)}</pre>
      </section>

      <section style={{marginTop: 24}}>
        <h2>Execution Result</h2>
        <pre style={{background:'#f3f3f3', padding:12, borderRadius:8}}>{JSON.stringify(exec, null, 2)}</pre>
      </section>
    </div>
  )
}
