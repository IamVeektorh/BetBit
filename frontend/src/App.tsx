import React, {useEffect, useState} from 'react'
import Login from './Login'

type OddsUpdate = {
  type: string
  market_id: number
  odds: number
}

export default function App() {
  const [updates, setUpdates] = useState<OddsUpdate[]>([])

  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8000/api/ws/odds')
    ws.onmessage = (ev) => {
      try {
        const data = JSON.parse(ev.data) as OddsUpdate
        setUpdates((s) => [data, ...s].slice(0, 20))
      } catch (e) {
        // ignore
      }
    }
    ws.onopen = () => console.log('ws open')
    ws.onclose = () => console.log('ws closed')
    return () => ws.close()
  }, [])

  return (
    <div style={{padding:20}}>
      <h1>BetBit — Sportsbook (Live Odds)</h1>
      <Login />
      <p>Live odds stream (simulated):</p>
      <ul>
        {updates.map((u, i) => (
          <li key={i}>{`market ${u.market_id}: ${u.odds}`}</li>
        ))}
      </ul>
    </div>
  )
}
