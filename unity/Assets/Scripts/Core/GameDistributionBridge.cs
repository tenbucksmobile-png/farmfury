#if GAMEDISTRIBUTION
using UnityEngine;

namespace FarmFury.Core
{
    /// <summary>
    /// GameDistribution build (define GAMEDISTRIBUTION, WebDemoBuilder.BuildGameDistribution). Their SDK is mandatory and
    /// is how the game earns there: it creates the "GameDistribution" object (the jslib SendMessages to that exact name)
    /// with WebDemo.GameDistributionKey, asks for an interstitial each time a level starts (GD paces how often one really
    /// shows), and freezes the game + mutes it while an ad plays (SDK_GAME_PAUSE / SDK_GAME_START).
    /// </summary>
    public class GameDistributionBridge : MonoBehaviour
    {
        private bool _adPaused;
        private float _timeScaleBefore = 1f;

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        private static void Boot()
        {
            if (string.IsNullOrEmpty(WebDemo.GameDistributionKey))
            {
                Debug.LogWarning("[GD] No Game Key in WebDemo.GameDistributionKey - SDK not started.");
                return;
            }
            var sdk = new GameObject("GameDistribution");
            sdk.SetActive(false);   // GameDistribution.Awake calls SDK_Init: set the key first
            sdk.AddComponent<GameDistribution>().GAME_KEY = WebDemo.GameDistributionKey;
            sdk.SetActive(true);

            var go = new GameObject("GameDistributionBridge");
            DontDestroyOnLoad(go);
            go.AddComponent<GameDistributionBridge>();
        }

        private void OnEnable()
        {
            GameDistribution.OnPauseGame += PauseForAd;
            GameDistribution.OnResumeGame += ResumeAfterAd;
        }

        private void OnDisable()
        {
            GameDistribution.OnPauseGame -= PauseForAd;
            GameDistribution.OnResumeGame -= ResumeAfterAd;
            if (GameManager.Instance != null) GameManager.Instance.OnLevelStarted -= OnLevelStarted;
        }

        private void Start()
        {
            if (GameManager.Instance != null) GameManager.Instance.OnLevelStarted += OnLevelStarted;
        }

        private void OnLevelStarted(LevelData level) => GameDistribution.Instance?.ShowAd();

        private void PauseForAd()
        {
            if (_adPaused) return;
            _adPaused = true;
            _timeScaleBefore = Time.timeScale;
            Time.timeScale = 0f;
            AudioListener.pause = true;
        }

        private void ResumeAfterAd()
        {
            if (!_adPaused) return;
            _adPaused = false;
            Time.timeScale = _timeScaleBefore;
            AudioListener.pause = false;
        }
    }
}
#endif
