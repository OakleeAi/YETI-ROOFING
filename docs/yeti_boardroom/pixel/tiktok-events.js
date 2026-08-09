/*
 * TikTok conversion events for Yeti Roofing (lead-gen funnel).
 *
 * Requires the base pixel (tiktok-base-pixel.html) to be loaded first, which
 * defines the global `ttq`. Every function guards on `ttq` so it is safe to call
 * even if the pixel is blocked or not yet loaded.
 *
 * Primary conversion = trackLeadFormSubmit() -> TikTok "SubmitForm" event.
 * Set that as the campaign optimization event once verified in Events Manager.
 *
 * Docs: https://ads.tiktok.com/help/article/standard-events-parameters
 */
(function (w) {
  function fire(event, params) {
    if (!w.ttq || typeof w.ttq.track !== 'function') return;
    w.ttq.track(event, params || {});
  }

  var TikTokEvents = {
    // Fire on quote / estimate form submission — PRIMARY conversion.
    leadFormSubmit: function (params) {
      fire('SubmitForm', Object.assign({
        contents: [{ content_id: 'quote_request', content_name: 'Free Estimate Request', content_type: 'lead' }]
      }, params));
    },

    // Fire on click-to-call or click-to-text.
    contact: function (params) {
      fire('Contact', params);
    },

    // Fire on "Get a Free Estimate" / primary CTA click.
    ctaClick: function (params) {
      fire('ClickButton', params);
    },

    // Fire when a service / pricing page is viewed.
    viewService: function (params) {
      fire('ViewContent', params);
    },

    // Fire when an inspection / appointment is booked.
    bookInspection: function (params) {
      fire('CompleteRegistration', params);
    }
  };

  w.TikTokEvents = TikTokEvents;

  /*
   * Optional zero-code binding via data attributes. Add to the site's markup:
   *   <form data-ttq="leadFormSubmit"> ... </form>   (fires on submit)
   *   <a href="tel:..." data-ttq="contact">Call</a>   (fires on click)
   *   <button data-ttq="ctaClick">Get a Free Estimate</button>
   */
  w.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('form[data-ttq]').forEach(function (el) {
      el.addEventListener('submit', function () {
        var fn = TikTokEvents[el.getAttribute('data-ttq')];
        if (fn) fn();
      });
    });
    document.querySelectorAll('[data-ttq]:not(form)').forEach(function (el) {
      el.addEventListener('click', function () {
        var fn = TikTokEvents[el.getAttribute('data-ttq')];
        if (fn) fn();
      });
    });
  });
})(window);
