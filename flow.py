"""Zero-dependency Prefect Managed env probe. No secrets."""
import time
from prefect import flow
from env_probe import environment

@flow(name="garcia-prefect-probe", retries=0, timeout_seconds=900, log_prints=True)
def prefect_probe(mode: str = "env") -> dict:
    start = time.time()
    env = environment()
    result = {"mode": mode, "environment": env, "probe_seconds": round(time.time() - start, 3)}
    print(result)
    return result
