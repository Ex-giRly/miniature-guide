def shutdown(message):
    print(message, flush=True)
    raise SystemExit

shutdown("System is shutting down...")