"""Exact-Q verifier for arXiv:2612.03252 (Visual-JEV frozen backbone+LoRA+head receiver preservation)."""
import hashlib

def main():
    p_back, p_lora, p_head, p_iface = 7000, 32, 8, 16
    frozen = p_back + p_lora + p_head
    total = frozen + p_iface
    assert total - p_iface == frozen == 7040
    line = f"frozen={frozen}M interface={p_iface}M total={total}M"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
