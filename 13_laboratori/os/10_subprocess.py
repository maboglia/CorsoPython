import subprocess

result = subprocess.run(
    ["ls", "-l"],          # lista: niente shell, niente injection
    capture_output=True,   # cattura stdout e stderr
    text=True,             # output come stringa
    check=True             # solleva errore se il comando fallisce
)
print(result.stdout)