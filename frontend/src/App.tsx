import { useEffect, useState } from 'react'
import {
  Clock,
  CheckCircle,
  XCircle,
  LoaderCircle,
} from 'lucide-react'

import { api } from './services/api'

type Status = 'loading' | 'connected' | 'error'

function App() {
  const [status, setStatus] =
    useState<Status>('loading')

  useEffect(() => {
    api.get('/health')
      .then((response) => {
        setStatus(
          response.data.status === 'ok'
            ? 'connected'
            : 'error'
        )
      })
      .catch(() => {
        setStatus('error')
      })
  }, [])

  return (
    <main className="flex min-h-screen items-center justify-center bg-slate-950 p-6">

      <div className="w-full max-w-md rounded-2xl border border-slate-800 bg-slate-900 p-10 text-center shadow-xl">

        <Clock className="mx-auto mb-5 h-14 w-14 text-blue-400" />

        <h1 className="text-4xl font-bold text-white">
          WorkLog
        </h1>

        <p className="mt-3 text-slate-400">
          Enterprise Employee Time Tracking System
        </p>

        <div className="mt-8 space-y-3">

          <div className="flex items-center gap-3 rounded-lg bg-emerald-500/10 p-4 text-emerald-400">
            <CheckCircle size={20} />
            Frontend initialized
          </div>

          {status === 'loading' && (
            <div className="flex items-center gap-3 rounded-lg bg-blue-500/10 p-4 text-blue-400">
              <LoaderCircle
                size={20}
                className="animate-spin"
              />
              Checking backend...
            </div>
          )}

          {status === 'connected' && (
            <>
              <div className="flex items-center gap-3 rounded-lg bg-emerald-500/10 p-4 text-emerald-400">
                <CheckCircle size={20} />
                Backend connected
              </div>

              <div className="flex items-center gap-3 rounded-lg bg-emerald-500/10 p-4 text-emerald-400">
                <CheckCircle size={20} />
                PostgreSQL connected
              </div>
            </>
          )}

          {status === 'error' && (
            <div className="flex items-center gap-3 rounded-lg bg-red-500/10 p-4 text-red-400">
              <XCircle size={20} />
              Backend or database unavailable
            </div>
          )}

        </div>

        <p className="mt-6 text-sm text-slate-500">
          Team 1 — Cloud Computing
        </p>
      </div>

    </main>
  )
}

export default App