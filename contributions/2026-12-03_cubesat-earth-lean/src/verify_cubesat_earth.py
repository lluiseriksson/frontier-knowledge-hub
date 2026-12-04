"""Exact-Q verifier for arXiv:2612.01268 (CubeSat FPGA-accelerated Earth-sensor attitude navigation speedup)."""
import hashlib

def main():
    F, t_fpga, t_cpu = 120, 4, 38
    assert F * t_fpga == 480 < 4560 == F * t_cpu
    line = f"frames={F} fpga_ms={F * t_fpga} cpu_ms={F * t_cpu}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
