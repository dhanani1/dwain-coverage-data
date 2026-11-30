# Frozen receiving-under rule (MSH): forward report

Written 2026-11-30 14:25 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on CAR, TB, 2026_12_BAL_HOU final, 2026_12_CAR_TB final (30 of 32 teams); stats last ingested 2026-11-30 08:55 ET
- Week 13: waiting on ARI, ATL, BUF, CAR, CHI, CIN, CLE, DAL, DEN, DET, GB, HOU, JAX, KC, LA, LAC, MIA, MIN, NE, NO, NYG, PHI, PIT, SEA, SF, TB, TEN, WAS, 2026_13_BUF_NE final, 2026_13_CAR_MIN final, 2026_13_CIN_CLE final, 2026_13_DAL_SEA final, 2026_13_DET_ATL final, 2026_13_GB_NO final, 2026_13_HOU_PIT final, 2026_13_JAX_CHI final, 2026_13_KC_LA final, 2026_13_LAC_TB final, 2026_13_MIA_DEN final, 2026_13_PHI_ARI final, 2026_13_SF_NYG final, 2026_13_WAS_TEN final (0 of 28 teams)

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13)]) | fired player-markets logged 218 | never had a DraftKings line 76 | settled bets 58 over 19 games
   pending prices by outcome: 48 without verified finals, 26 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 8, 'roi': 0.203}} | quote age at kickoff, hours: median 2.8, max 16.2 | model cutoffs used: ['2026 wk 9']
   net ROI -5.1% | hit 50.0% | game-clustered 90% -29.4% to +20.3%, 95% -34.4% to +25.9% | P(ROI >= 10%) 16% | control (all other logged DK receiving unders): n 654, ROI -1.5%
   health comparison: 690/712 lines with all fields
   health beyond price only: coef +0.038 (se 0.098, p 0.699), n 690, games 36
   health beyond price + role (his share of the team's posted lines): coef +0.038 (se 0.097, p 0.698), n 690, games 36
```
