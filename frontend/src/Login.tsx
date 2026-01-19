import React, {useState} from 'react'

export default function Login() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [me, setMe] = useState<any>(null)

  const login = async (e: React.FormEvent) => {
    e.preventDefault()
    const fd = new FormData()
    fd.append('username', email)
    fd.append('password', password)
    const res = await fetch('/api/token', { method: 'POST', body: fd })
    if (!res.ok) return alert('Login failed')
    const data = await res.json()
    localStorage.setItem('access_token', data.access_token)
    alert('Saved token')
  }

  const whoami = async () => {
    const token = localStorage.getItem('access_token')
    if (!token) return alert('No token')
    const res = await fetch('/api/me', { headers: { Authorization: `Bearer ${token}` } })
    if (!res.ok) return alert('Failed')
    const d = await res.json()
    setMe(d)
  }

  return (
    <div style={{marginTop:20}}>
      <form onSubmit={login}>
        <input placeholder="email" value={email} onChange={e=>setEmail(e.target.value)} />
        <input placeholder="password" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
        <button type="submit">Login</button>
      </form>
      <button onClick={whoami}>Call /api/me</button>
      {me && <pre>{JSON.stringify(me, null, 2)}</pre>}
    </div>
  )
}
