import os

# CYBER//NET keeps rooms, teams and analysis state in memory.
# One worker keeps that state shared. Threads handle many players.
workers = 1
worker_class = "gthread"
threads = int(os.environ.get("WEB_THREADS", "8"))

bind = "0.0.0.0:" + str(os.environ.get("PORT", "10000"))

timeout = 120
graceful_timeout = 30
keepalive = 5

accesslog = "-"
errorlog = "-"
loglevel = "info"
