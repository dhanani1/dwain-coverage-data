# Frozen receiving-under rule (MSH): forward report

Written 2026-12-19 10:17 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on 2026_12_BAL_HOU final (32 of 32 teams); stats last ingested 2026-12-01 07:37 ET
- Week 13: all games and stats verified (28 of 28 teams); stats last ingested 2026-12-08 09:27 ET
- Week 14: waiting on 2026_14_HOU_WAS final (30 of 30 teams); stats last ingested 2026-12-15 09:06 ET
- Week 15: waiting on ARI, ATL, BAL, BUF, CAR, CHI, CIN, CLE, DAL, DEN, DET, GB, HOU, IND, JAX, KC, LA, LV, MIA, MIN, NE, NO, NYG, NYJ, PHI, PIT, SEA, TB, TEN, WAS, 2026_15_ATL_WAS final, 2026_15_BAL_PIT final, 2026_15_CHI_BUF final, 2026_15_CIN_CAR final, 2026_15_CLE_NYG final, 2026_15_DAL_LA final, 2026_15_DEN_LV final, 2026_15_DET_MIN final, 2026_15_IND_TEN final, 2026_15_JAX_HOU final, 2026_15_MIA_GB final, 2026_15_NE_KC final, 2026_15_NO_TB final, 2026_15_NYJ_ARI final, 2026_15_SEA_PHI final (2 of 32 teams); stats last ingested 2026-12-18 18:28 ET

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13), np.int64(14), np.int64(15)]) | fired player-markets logged 440 | never had a DraftKings line 150 | settled bets 122 over 39 games
   pending prices by outcome: 48 without verified finals, 48 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 10, 'roi': 0.114}, 13: {'bets': 32, 'roi': -0.408}, 14: {'bets': 30, 'roi': 0.316}} | quote age at kickoff, hours: median 4.2, max 92.9 | model cutoffs used: ['2026 wk 9']
   net ROI -5.7% | hit 50.0% | game-clustered 90% -23.7% to +13.6%, 95% -26.6% to +17.7% | P(ROI >= 10%) 9% | control (all other logged DK receiving unders): n 1126, ROI -9.3%
   health comparison: 1222/1248 lines with all fields
   health beyond price only: coef -0.011 (se 0.083, p 0.895), n 1222, games 64
   health beyond price + role (his share of the team's posted lines): coef -0.010 (se 0.083, p 0.905), n 1222, games 64
```
