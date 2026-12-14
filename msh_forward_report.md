# Frozen receiving-under rule (MSH): forward report

Written 2026-12-14 18:30 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on 2026_12_BAL_HOU final (32 of 32 teams); stats last ingested 2026-12-01 07:37 ET
- Week 13: all games and stats verified (28 of 28 teams); stats last ingested 2026-12-08 09:27 ET
- Week 14: waiting on JAX, PIT, 2026_14_HOU_WAS final, 2026_14_PIT_JAX final (28 of 30 teams); stats last ingested 2026-12-14 10:20 ET
- Week 15: waiting on ARI, ATL, BAL, BUF, CAR, CHI, CIN, CLE, DAL, DEN, DET, GB, HOU, IND, JAX, KC, LA, LAC, LV, MIA, MIN, NE, NO, NYG, NYJ, PHI, PIT, SEA, SF, TB, TEN, WAS, 2026_15_ATL_WAS final, 2026_15_BAL_PIT final, 2026_15_CHI_BUF final, 2026_15_CIN_CAR final, 2026_15_CLE_NYG final, 2026_15_DAL_LA final, 2026_15_DEN_LV final, 2026_15_DET_MIN final, 2026_15_IND_TEN final, 2026_15_JAX_HOU final, 2026_15_MIA_GB final, 2026_15_NE_KC final, 2026_15_NO_TB final, 2026_15_NYJ_ARI final, 2026_15_SEA_PHI final, 2026_15_SF_LAC final (0 of 32 teams)

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13), np.int64(14), np.int64(15)]) | fired player-markets logged 386 | never had a DraftKings line 110 | settled bets 118 over 38 games
   pending prices by outcome: 72 without verified finals, 48 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 10, 'roi': 0.114}, 13: {'bets': 32, 'roi': -0.408}, 14: {'bets': 26, 'roi': 0.306}} | quote age at kickoff, hours: median 4.2, max 92.9 | model cutoffs used: ['2026 wk 9']
   net ROI -7.2% | hit 49.2% | game-clustered 90% -25.8% to +12.9%, 95% -29.1% to +16.9% | P(ROI >= 10%) 8% | control (all other logged DK receiving unders): n 1106, ROI -8.9%
   health comparison: 1198/1224 lines with all fields
   health beyond price only: coef -0.003 (se 0.083, p 0.975), n 1198, games 63
   health beyond price + role (his share of the team's posted lines): coef -0.001 (se 0.083, p 0.986), n 1198, games 63
```
