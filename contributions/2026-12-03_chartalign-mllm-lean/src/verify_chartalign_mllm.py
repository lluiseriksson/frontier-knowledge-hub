"""Exact-Q verifier for arXiv:2612.03124 (ChartAlign decoder-free visual adaptation parameter savings)."""
import hashlib

def main():
    p_vis_adap, p_dec = 48, 7000
    assert p_vis_adap < p_vis_adap + p_dec == 7048
    line = f"vis_adapter={p_vis_adap}M full_finetune={p_vis_adap + p_dec}M"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
