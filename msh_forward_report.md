# Frozen receiving-under rule (MSH): forward report

Written 2026-12-11 14:17 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on 2026_12_BAL_HOU final (32 of 32 teams); stats last ingested 2026-12-01 07:37 ET
- Week 13: all games and stats verified (28 of 28 teams); stats last ingested 2026-12-08 09:27 ET
- Week 14: waiting on ATL, BAL, BUF, CAR, CHI, CIN, CLE, DEN, DET, GB, HOU, IND, JAX, KC, LA, LAC, LV, MIA, NO, NYG, NYJ, PHI, PIT, SEA, SF, TB, TEN, WAS, 2026_14_ATL_CLE final, 2026_14_BUF_GB final, 2026_14_CHI_MIA final, 2026_14_DEN_NYJ final, 2026_14_HOU_WAS final, 2026_14_IND_PHI final, 2026_14_KC_CIN final, 2026_14_LAC_LV final, 2026_14_LA_SF final, 2026_14_NO_CAR final, 2026_14_NYG_SEA final, 2026_14_PIT_JAX final, 2026_14_TB_BAL final, 2026_14_TEN_DET final (2 of 30 teams); stats last ingested 2026-12-11 10:18 ET

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13), np.int64(14)]) | fired player-markets logged 354 | never had a DraftKings line 106 | settled bets 92 over 29 games
   pending prices by outcome: 267 without verified finals, 36 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 10, 'roi': 0.114}, 13: {'bets': 32, 'roi': -0.408}} | quote age at kickoff, hours: median 4.2, max 92.9 | model cutoffs used: ['2026 wk 9']
   net ROI -17.9% | hit 43.5% | game-clustered 90% -38.9% to +5.1%, 95% -42.7% to +9.4% | P(ROI >= 10%) 2% | control (all other logged DK receiving unders): n 878, ROI -4.3%
   health comparison: 948/970 lines with all fields
   health beyond price only: coef +0.085 (se 0.093, p 0.359), n 948, games 51
   health beyond price + role (his share of the team's posted lines): coef +0.087 (se 0.093, p 0.347), n 948, games 51
```
