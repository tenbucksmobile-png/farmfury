using System;
using FarmFury.Shared.UI;
using UnityEngine;
using UnityEngine.UI;

namespace FarmFury.UI
{
    /// <summary>
    /// The neutral age screen (mixed audience, 2026-12-15: Google Play rejected 1.0.1 as 13+ because the listing appeals
    /// to children, so Cannonfire is in the Families policy for all ages and asks the player's age once, on first
    /// launch). Neutral per Google's Families guidance: it asks for a year of birth without saying what any answer
    /// unlocks, starts blank (no pre-filled adult year) and has no skip. The answer is stored
    /// (<see cref="Core.SaveManager.BirthYear"/>); GameFlow passes it to AdManager.SetAudience on every launch. Players
    /// who may be under 13 get child-directed ads and no consent / tracking prompts.
    /// </summary>
    public class AgeGateScreen : OverlayScreen
    {
        /// <summary>Under this age a player gets child-directed treatment (COPPA).</summary>
        public const int AgeOfConsent = 13;
        private const int OldestYearSpan = 100;

        private readonly Text _year;
        private readonly Button _confirm;
        private readonly Action<int> _answered;
        private int _value;   // 0 = nothing picked yet
        private bool _done;

        private static int ThisYear => DateTime.Now.Year;

        /// <summary>True if a player born in <paramref name="birthYear"/> may be under <see cref="AgeOfConsent"/> today:
        /// with only the year known, someone who turns 13 later this year is still 12, so the boundary year counts as a
        /// child.</summary>
        public static bool IsChild(int birthYear) => ThisYear - birthYear <= AgeOfConsent;

        public AgeGateScreen(Transform canvas, MenuArt art, ShopArt shop, Action<int> answered)
            : base(canvas, "AgeGate", art, shop)
        {
            _answered = answered;
            BackButton.gameObject.SetActive(false);   // no skip

            var question = UIKit.Label(Rect, "Question", "What year were you born?", 72, TextAnchor.MiddleCenter, UIKit.Accent);
            question.fontStyle = FontStyle.Bold;
            question.gameObject.AddComponent<Outline>().effectDistance = new Vector2(4f, -4f);
            UIKit.Place(question.rectTransform, new Vector2(0.5f, 0.5f), new Vector2(0.5f, 0.5f), new Vector2(0f, 250f), new Vector2(1500f, 110f));

            var box = UIKit.Panel(Rect, "YearBox", new Color(0f, 0f, 0f, 0.55f));
            UIKit.Place(box.rectTransform, new Vector2(0.5f, 0.5f), new Vector2(0.5f, 0.5f), new Vector2(0f, 60f), new Vector2(420f, 170f));
            _year = UIKit.Label(box.transform, "Year", "", 110, TextAnchor.MiddleCenter, Color.white);
            UIKit.Stretch(_year.rectTransform);

            Step("Minus10", "<<", -10, -560f);
            Step("Minus1", "<", -1, -330f);
            Step("Plus1", ">", 1, 330f);
            Step("Plus10", ">>", 10, 560f);

            _confirm = PlaqueButton(Rect, "ConfirmButton", "OK", 52, Confirm);
            UIKit.Place(_confirm.image.rectTransform, new Vector2(0.5f, 0.5f), new Vector2(0.5f, 0.5f), new Vector2(0f, -170f), new Vector2(320f, 120f));
            var colors = _confirm.colors;
            colors.disabledColor = new Color(1f, 1f, 1f, 0.4f);
            _confirm.colors = colors;
            Refresh();
        }

        private void Step(string name, string label, int delta, float x)
        {
            var button = PlaqueButton(Rect, name, label, 56, () => Nudge(delta));
            UIKit.Place(button.image.rectTransform, new Vector2(0.5f, 0.5f), new Vector2(0.5f, 0.5f), new Vector2(x, 60f), new Vector2(170f, 130f));
        }

        private void Nudge(int delta)
        {
            // From blank, the first press starts at this year (the youngest answer), never at an adult default.
            int start = _value == 0 ? ThisYear : _value + delta;
            _value = Mathf.Clamp(start, ThisYear - OldestYearSpan, ThisYear);
            Refresh();
        }

        private void Refresh()
        {
            _year.text = _value == 0 ? "- - - -" : _value.ToString();
            _confirm.interactable = _value != 0;
        }

        private void Confirm()
        {
            if (_value == 0) return;
            _done = true;
            base.Hide();
            _answered?.Invoke(_value);
        }

        protected override void OnShow()
        {
            _done = false;
            _value = 0;
            Refresh();
        }

        /// <summary>Esc / Android back can't dismiss it: only an answer closes it.</summary>
        public override void Hide()
        {
            if (_done) base.Hide();
        }
    }
}
