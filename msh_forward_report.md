# Frozen receiving-under rule (MSH): forward report

Written 2026-11-29 12:12 ET. Rule frozen 2026-11-13. Prices are the last pre-kickoff DraftKings snapshot. Uncertainty is clustered by game.

- Week 10: all games and stats verified (28 of 28 teams); stats last ingested 2026-11-17 08:58 ET
- Week 11: all games and stats verified (26 of 26 teams); stats last ingested 2026-11-25 14:25 ET
- Week 12: waiting on ARI, ATL, BAL, CAR, CIN, CLE, HOU, IND, JAX, LAC, LV, MIA, MIN, NE, NO, NYG, NYJ, SEA, SF, TB, TEN, WAS, 2026_12_ATL_MIN final, 2026_12_BAL_HOU final, 2026_12_CAR_TB final, 2026_12_LV_CLE final, 2026_12_NE_LAC final, 2026_12_NO_CIN final, 2026_12_NYG_IND final, 2026_12_NYJ_MIA final, 2026_12_SEA_SF final, 2026_12_TEN_JAX final, 2026_12_WAS_ARI final (10 of 32 teams); stats last ingested 2026-11-28 10:37 ET

```
MSH excluded 1 mixed-game snapshot(s) from grading: [(11, '2026-11-16 09:33')]
MSH excluded 6 snapshot(s) awaiting approved model and training cutoff evidence
FORWARD (weeks [np.int64(10), np.int64(11), np.int64(12)]) | fired player-markets logged 206 | never had a DraftKings line 64 | settled bets 52 over 17 games
   pending prices by outcome: 228 without verified finals, 16 without a matched official result
   by week: {10: {'bets': 24, 'roi': -0.157}, 11: {'bets': 26, 'roi': -0.031}, 12: {'bets': 2, 'roi': 0.789}} | quote age at kickoff, hours: median 2.9, max 16.2 | model cutoffs used: ['2026 wk 9']
   net ROI -5.8% | hit 50.0% | game-clustered 90% -31.0% to +22.5%, 95% -35.2% to +28.1% | P(ROI >= 10%) 17% | control (all other logged DK receiving unders): n 490, ROI +2.6%
   health comparison: 524/542 lines with all fields
   health beyond price only: coef +0.084 (se 0.112, p 0.453), n 524, games 27
   health beyond price + role (his share of the team's posted lines): coef +0.085 (se 0.112, p 0.447), n 524, games 27
```
