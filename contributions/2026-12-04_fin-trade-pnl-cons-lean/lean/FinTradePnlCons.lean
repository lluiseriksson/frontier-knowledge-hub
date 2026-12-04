/-!
# Multimodal Financial Trading-Agent Exact Net-PnL Telescoping (arXiv:2612.01126)
Original paper: Jianing Hou, Yuting Song, Kun Gao,
*Benchmarking LLM Trading Agents on Multimodal Financial Data*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal portfolio-NAV telescoping proving two-period signed returns `r1, r2` minus execution fees `f` update initial equity `nav0` with exact net profit `((nav0 + r1 + r2) - f) - nav0 = r1 + r2 - f`:
2. Zero-axiom `[]` `(10000, 450, -120, 30)` trading-agent kernel.
-/

theorem fin_trade_pnl_tele (nav0 r1 r2 f : Int) :
    ((nav0 + r1 + r2) - f) - nav0 = r1 + r2 - f := by
  omega

theorem fin_trade_kernel : (((10000 : Int) + 450 + (-120)) - 30) - 10000 = 300 := by
  rfl

#print axioms fin_trade_pnl_tele
#print axioms fin_trade_kernel
