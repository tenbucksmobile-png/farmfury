GameDistribution Unity SDK (github.com/GameDistribution/gd-sdk-unity, GameDistribution_Unity.unitypackage, 2026-12-22):
only GameDistribution.cs and GDPlugin.jslib (Pointer_stringify -> UTF8ToString: removed in Unity 6's Emscripten; ShowAd / ShowRewardedAd / PreloadRewardedAd / SendEvent made public, they were internal and our code is in another assembly).
No demo, no prefab: Core/GameDistributionBridge.cs creates the "GameDistribution" GameObject (the jslib SendMessages
to that exact name) with the Game Key. Compiled only with the GAMEDISTRIBUTION define (WebDemoBuilder.BuildGameDistribution).
