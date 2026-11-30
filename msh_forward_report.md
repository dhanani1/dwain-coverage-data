# Frozen receiving-under rule (MSH): forward report

Written 2026-11-29 21:30 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on ARI, CAR, CLE, LAC, LV, NE, SEA, SF, TB, WAS, 2026_12_BAL_HOU final, 2026_12_CAR_TB final, 2026_12_LV_CLE final, 2026_12_NE_LAC final, 2026_12_SEA_SF final, 2026_12_WAS_ARI final (22 of 32 teams); stats last ingested 2026-11-29 18:36 ET

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12)]) | fired player-markets logged 206 | never had a DraftKings line 64 | settled bets 54 over 18 games
   pending prices by outcome: 134 without verified finals, 18 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 4, 'roi': -0.106}} | quote age at kickoff, hours: median 2.2, max 16.2 | model cutoffs used: ['2026 wk 9']
   net ROI -9.2% | hit 48.1% | game-clustered 90% -34.0% to +17.9%, 95% -39.0% to +23.2% | P(ROI >= 10%) 12% | control (all other logged DK receiving unders): n 580, ROI +1.8%
   health comparison: 614/634 lines with all fields
   health beyond price only: coef +0.077 (se 0.102, p 0.450), n 614, games 32
   health beyond price + role (his share of the team's posted lines): coef +0.077 (se 0.101, p 0.449), n 614, games 32
```
