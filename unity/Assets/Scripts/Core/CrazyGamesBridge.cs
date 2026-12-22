#if CRAZYGAMES
using CrazyGames;
using UnityEngine;

namespace FarmFury.Core
{
    /// <summary>
    /// CrazyGames build (branch crazygames, off web-demo): starts the CrazyGames SDK at boot and tells it when the
    /// player is actually playing. GameplayStart while a level is running and unfrozen (GameState.Playing,
    /// timeScale > 0); GameplayStop on pause, the character swap / Locker freeze, results and every menu - CrazyGames
    /// requires a stop on every break. HappyTime on a 3-star clear (their docs: use sparingly). Nothing else (no ads,
    /// no purchases, no data module) - this is a Basic Launch integration.
    /// </summary>
    public class CrazyGamesBridge : MonoBehaviour
    {
        private bool _ready;
        private bool _playing;
        private GameState _lastState = (GameState)(-1);

        [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
        private static void Boot()
        {
            var go = new GameObject("CrazyGamesBridge");
            DontDestroyOnLoad(go);
            go.AddComponent<CrazyGamesBridge>();
        }

        private void Start()
        {
            if (!CrazySDK.IsAvailable) return;
            CrazySDK.Init(() => _ready = true);
        }

        private void Update()
        {
            if (!_ready || GameManager.Instance == null) return;

            var state = GameManager.Instance.State;
            bool playing = state == GameState.Playing && Time.timeScale > 0f;
            if (playing != _playing)
            {
                _playing = playing;
                if (playing) CrazySDK.Game.GameplayStart(); else CrazySDK.Game.GameplayStop();
            }

            if (state != _lastState)
            {
                if (state == GameState.LevelComplete && GameManager.Instance.RunState.starsEarned >= 3)
                {
                    CrazySDK.Game.HappyTime();
                }
                _lastState = state;
            }
        }
    }
}
#endif
