(function () {
  var ENDPOINT = "https://formsubmit.co/ajax/ben@gutterclearsolutions.com";

  function statusEl(form) {
    var el = form.querySelector(".form-status");
    if (el) return el;
    el = document.createElement("p");
    el.className = "form-status font-poppins text-sm leading-6 mt-3";
    var btn = form.querySelector('button[type="submit"]');
    if (btn) btn.insertAdjacentElement("afterend", el);
    else form.appendChild(el);
    return el;
  }

  function setStatus(form, type, text) {
    var el = statusEl(form);
    el.textContent = text;
    el.style.color = type === "error" ? "#ffb4b4" : "#74cf4f";
  }

  function send(form) {
    var honey = form.querySelector('[name="_honey"]');
    if (honey && honey.value) return Promise.resolve();

    var data = {};
    new FormData(form).forEach(function (value, key) {
      if (key !== "_honey") data[key] = value;
    });
    data._captcha = "false";
    data._template = "table";
    if (!data._subject) data._subject = "Website form — Gutter Clear Solutions";

    var btn = form.querySelector('button[type="submit"]');
    var original = btn ? btn.textContent : "";
    if (btn) {
      btn.disabled = true;
      btn.style.opacity = "0.7";
      btn.textContent = "Sending...";
    }

    return fetch(ENDPOINT, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json"
      },
      body: JSON.stringify(data)
    })
      .then(function (res) {
        return res.json().then(function (json) {
          if (!res.ok) throw new Error((json && json.message) || "Send failed");
          return json;
        });
      })
      .then(function () {
        form.reset();
        setStatus(form, "ok", "Thanks! We received your message and will be in touch soon.");
      })
      .catch(function () {
        setStatus(
          form,
          "error",
          "Sorry, something went wrong. Please call (470) 450-8128 or email ben@gutterclearsolutions.com."
        );
      })
      .finally(function () {
        if (btn) {
          btn.disabled = false;
          btn.style.opacity = "";
          btn.textContent = original;
        }
      });
  }

  document.querySelectorAll(".js-quote-form, .js-contact-form, .js-newsletter-form").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) {
        form.reportValidity();
        return;
      }
      send(form);
    });
  });
})();
