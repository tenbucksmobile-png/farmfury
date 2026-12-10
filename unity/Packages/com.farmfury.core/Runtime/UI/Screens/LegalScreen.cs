using FarmFury.Shared.Monetisation;
using UnityEngine;
using UnityEngine.UI;

namespace FarmFury.Shared.UI
{
    /// <summary>
    /// Arcade's Legal screen (Settings -> Policies): the Legal sign and two plaque buttons that open the franchise
    /// Privacy Policy and Terms of Use pages in the system browser, each behind the parental gate.
    /// Core 0.5.0: a third "Privacy Choices" button reopens Google's consent form (UMP) - shown only in a
    /// general-audience game when the user's region requires it (<see cref="PrivacyConsent.PrivacyOptionsRequired"/>),
    /// as Google's consent policy asks.
    /// </summary>
    public class LegalScreen : OverlayScreen
    {
        private const string PrivacyPolicyUrl = "https://www.farmfurygames.com/privacy/";
        private const string TermsOfUseUrl = "https://www.farmfurygames.com/terms/";
        private static readonly Vector2 ButtonSize = new(460f, 110f);
        private const float ButtonGap = 24f;
        private const float CentreY = -60f;

        private readonly Button _privacy;
        private readonly Button _terms;
        private readonly Button _choices;

        public LegalScreen(Transform canvas, MenuArtBase art, ShopArtBase shop, ParentalGate gate) : base(canvas, "Legal", art, shop)
        {
            HeaderSign(Shop.legalSign, "LEGAL");

            _privacy = PlaqueButton(Rect, "PrivacyPolicyButton", "Privacy Policy", 40, () => gate.Ask(() => Application.OpenURL(PrivacyPolicyUrl)));
            _terms = PlaqueButton(Rect, "TermsOfUseButton", "Terms of Use", 40, () => gate.Ask(() => Application.OpenURL(TermsOfUseUrl)));
            _choices = PlaqueButton(Rect, "PrivacyChoicesButton", "Privacy Choices", 40, () => PrivacyConsent.ShowPrivacyOptions());
            Layout();
        }

        protected override void OnShow()
        {
            base.OnShow();
            Layout();
        }

        private void Layout()
        {
            bool choices = PrivacyConsent.PrivacyOptionsRequired;
            _choices.gameObject.SetActive(choices);
            var buttons = choices ? new[] { _privacy, _terms, _choices } : new[] { _privacy, _terms };
            float step = ButtonSize.y + ButtonGap;
            float top = CentreY + step * (buttons.Length - 1) * 0.5f;
            for (int i = 0; i < buttons.Length; i++)
            {
                UIKit.Place(buttons[i].image.rectTransform, new Vector2(0.5f, 0.5f), new Vector2(0.5f, 0.5f),
                    new Vector2(0f, top - step * i), ButtonSize);
            }
        }
    }
}
