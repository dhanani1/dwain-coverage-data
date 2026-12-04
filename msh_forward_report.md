# Frozen receiving-under rule (MSH): forward report

Written 2026-12-04 13:01 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on 2026_12_BAL_HOU final (32 of 32 teams); stats last ingested 2026-12-01 07:37 ET
- Week 13: waiting on ARI, ATL, BUF, CAR, CHI, CIN, CLE, DAL, DEN, DET, GB, HOU, JAX, LAC, MIA, MIN, NE, NO, NYG, PHI, PIT, SEA, SF, TB, TEN, WAS, 2026_13_BUF_NE final, 2026_13_CAR_MIN final, 2026_13_CIN_CLE final, 2026_13_DAL_SEA final, 2026_13_DET_ATL final, 2026_13_GB_NO final, 2026_13_HOU_PIT final, 2026_13_JAX_CHI final, 2026_13_LAC_TB final, 2026_13_MIA_DEN final, 2026_13_PHI_ARI final, 2026_13_SF_NYG final, 2026_13_WAS_TEN final (2 of 28 teams); stats last ingested 2026-12-04 08:47 ET

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13)]) | fired player-markets logged 288 | never had a DraftKings line 88 | settled bets 62 over 21 games
   pending prices by outcome: 246 without verified finals, 26 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 10, 'roi': 0.114}, 13: {'bets': 2, 'roi': -1.0}} | quote age at kickoff, hours: median 2.8, max 27.6 | model cutoffs used: ['2026 wk 9']
   net ROI -8.8% | hit 48.4% | game-clustered 90% -32.4% to +15.3%, 95% -37.4% to +20.0% | P(ROI >= 10%) 10% | control (all other logged DK receiving unders): n 698, ROI -3.4%
   health comparison: 738/760 lines with all fields
   health beyond price only: coef +0.038 (se 0.092, p 0.679), n 738, games 38
   health beyond price + role (his share of the team's posted lines): coef +0.037 (se 0.091, p 0.682), n 738, games 38
```
