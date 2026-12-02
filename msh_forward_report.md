# Frozen receiving-under rule (MSH): forward report

Written 2026-12-02 15:45 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on 2026_12_BAL_HOU final (32 of 32 teams); stats last ingested 2026-12-01 07:37 ET
- Week 13: waiting on ARI, ATL, BUF, CAR, CHI, CIN, CLE, DAL, DEN, DET, GB, HOU, JAX, KC, LA, LAC, MIA, MIN, NE, NO, NYG, PHI, PIT, SEA, SF, TB, TEN, WAS, 2026_13_BUF_NE final, 2026_13_CAR_MIN final, 2026_13_CIN_CLE final, 2026_13_DAL_SEA final, 2026_13_DET_ATL final, 2026_13_GB_NO final, 2026_13_HOU_PIT final, 2026_13_JAX_CHI final, 2026_13_KC_LA final, 2026_13_LAC_TB final, 2026_13_MIA_DEN final, 2026_13_PHI_ARI final, 2026_13_SF_NYG final, 2026_13_WAS_TEN final (0 of 28 teams)

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13)]) | fired player-markets logged 228 | never had a DraftKings line 72 | settled bets 60 over 20 games
   pending prices by outcome: 224 without verified finals, 26 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 10, 'roi': 0.114}} | quote age at kickoff, hours: median 2.8, max 23.5 | model cutoffs used: ['2026 wk 9']
   net ROI -5.7% | hit 50.0% | game-clustered 90% -29.6% to +19.6%, 95% -33.8% to +24.5% | P(ROI >= 10%) 14% | control (all other logged DK receiving unders): n 674, ROI -2.7%
   health comparison: 712/734 lines with all fields
   health beyond price only: coef +0.032 (se 0.095, p 0.737), n 712, games 37
   health beyond price + role (his share of the team's posted lines): coef +0.032 (se 0.095, p 0.739), n 712, games 37
```
