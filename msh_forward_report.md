# Frozen receiving-under rule (MSH): forward report

Written 2026-12-21 14:18 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on 2026_12_BAL_HOU final (32 of 32 teams); stats last ingested 2026-12-01 07:37 ET
- Week 13: all games and stats verified (28 of 28 teams); stats last ingested 2026-12-08 09:27 ET
- Week 14: waiting on 2026_14_HOU_WAS final (30 of 30 teams); stats last ingested 2026-12-15 09:06 ET
- Week 15: waiting on KC, NE, 2026_15_NE_KC final (30 of 32 teams); stats last ingested 2026-12-21 10:25 ET
- Week 16: waiting on ARI, ATL, BAL, BUF, CAR, CHI, CIN, CLE, DAL, DEN, DET, GB, HOU, IND, JAX, KC, LA, LAC, LV, MIA, MIN, NE, NO, NYG, NYJ, PHI, PIT, SEA, SF, TB, TEN, WAS, 2026_16_ARI_NO final, 2026_16_BUF_DEN final, 2026_16_CAR_PIT final, 2026_16_CIN_IND final, 2026_16_CLE_BAL final, 2026_16_GB_CHI final, 2026_16_HOU_PHI final, 2026_16_JAX_DAL final, 2026_16_LAC_MIA final, 2026_16_LA_SEA final, 2026_16_NE_NYJ final, 2026_16_NYG_DET final, 2026_16_SF_KC final, 2026_16_TB_ATL final, 2026_16_TEN_LV final, 2026_16_WAS_MIN final (0 of 32 teams)

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12), np.int64(13), np.int64(14), np.int64(15), np.int64(16)]) | fired player-markets logged 456 | never had a DraftKings line 144 | settled bets 138 over 45 games
   pending prices by outcome: 74 without verified finals, 50 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 10, 'roi': 0.114}, 13: {'bets': 32, 'roi': -0.408}, 14: {'bets': 30, 'roi': 0.316}, 15: {'bets': 16, 'roi': 0.049}} | quote age at kickoff, hours: median 4.2, max 92.9 | model cutoffs used: ['2026 wk 9']
   net ROI -4.5% | hit 50.7% | game-clustered 90% -21.8% to +14.4%, 95% -24.9% to +17.9% | P(ROI >= 10%) 10% | control (all other logged DK receiving unders): n 1357, ROI -9.6%
   health comparison: 1461/1495 lines with all fields
   health beyond price only: coef -0.003 (se 0.076, p 0.965), n 1461, games 76
   health beyond price + role (his share of the team's posted lines): coef -0.002 (se 0.076, p 0.979), n 1461, games 76
```
