import subprocess
import logging
from typing import List, Tuple, Optional

logger = logging.getLogger(__name__)

def run_command(cmd: List[str], check: bool = True, timeout: int = 30) -> Tuple[int, str, str]:
    """
    Safely runs a system command using subprocess without shell=True to prevent injection.
    Returns (returncode, stdout, stderr).
    """
    try:
        logger.debug(f"Executing: {' '.join(cmd)}")
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            check=check,
            timeout=timeout
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        logger.error(f"Command failed with code {e.returncode}: {' '.join(cmd)}")
        logger.error(f"Stderr: {e.stderr}")
        if check:
            raise RuntimeError(f"Command execution failed: {e.stderr}")
        return e.returncode, e.stdout, e.stderr
    except subprocess.TimeoutExpired as e:
        logger.error(f"Command timed out: {' '.join(cmd)}")
        if check:
            raise RuntimeError(f"Command execution timed out: {' '.join(cmd)}")
        return -1, "", "Timeout expired"
    except Exception as e:
        logger.error(f"Failed to execute command {' '.join(cmd)}: {e}")
        if check:
            raise RuntimeError(f"Unexpected error executing command: {e}")
        return -1, "", str(e)
