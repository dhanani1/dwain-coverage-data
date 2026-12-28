# Frozen receiving-under rule (MSH): forward report

Written 2026-12-28 14:18 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on 2026_12_BAL_HOU final (32 of 32 teams); stats last ingested 2026-12-01 07:37 ET
- Week 13: all games and stats verified (28 of 28 teams); stats last ingested 2026-12-08 09:27 ET
- Week 14: waiting on 2026_14_HOU_WAS final (30 of 30 teams); stats last ingested 2026-12-15 09:06 ET
- Week 15: all games and stats verified (32 of 32 teams); stats last ingested 2026-12-22 11:24 ET
- Week 16: waiting on DET, NYG, 2026_16_CLE_BAL final, 2026_16_NYG_DET final (30 of 32 teams); stats last ingested 2026-12-28 10:19 ET
- Week 17: waiting on ARI, ATL, BAL, BUF, CAR, CHI, CIN, CLE, DAL, DEN, DET, GB, HOU, IND, JAX, KC, LA, LAC, LV, MIA, MIN, NE, NO, NYG, NYJ, PHI, PIT, SEA, SF, TB, TEN, WAS, 2026_17_BAL_CIN final, 2026_17_BUF_MIA final, 2026_17_DEN_NE final, 2026_17_DET_CHI final, 2026_17_HOU_GB final, 2026_17_IND_CLE final, 2026_17_KC_LAC final, 2026_17_LA_TB final, 2026_17_LV_ARI final, 2026_17_MIN_NYJ final, 2026_17_NO_ATL final, 2026_17_NYG_DAL final, 2026_17_PHI_SF final, 2026_17_PIT_TEN final, 2026_17_SEA_CAR final, 2026_17_WAS_JAX final (0 of 32 teams)

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13), np.int64(14), np.int64(15), np.int64(16), np.int64(17)]) | fired player-markets logged 522 | never had a DraftKings line 180 | settled bets 144 over 46 games
   pending prices by outcome: 48 without verified finals, 50 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 10, 'roi': 0.114}, 13: {'bets': 32, 'roi': -0.408}, 14: {'bets': 30, 'roi': 0.316}, 15: {'bets': 22, 'roi': -0.16}} | quote age at kickoff, hours: median 4.2, max 92.9 | model cutoffs used: ['2026 wk 9']
   net ROI -7.3% | hit 49.3% | game-clustered 90% -23.3% to +11.8%, 95% -26.1% to +15.5% | P(ROI >= 10%) 7% | control (all other logged DK receiving unders): n 1377, ROI -9.3%
   health comparison: 1485/1521 lines with all fields
   health beyond price only: coef +0.006 (se 0.074, p 0.936), n 1485, games 77
   health beyond price + role (his share of the team's posted lines): coef +0.007 (se 0.075, p 0.923), n 1485, games 77
```
