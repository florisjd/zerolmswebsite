// Preselect what the visitor is asking about from links such as /contact?intent=trial
(function () {
  var p = new URLSearchParams(location.search).get("intent");
  var s = document.getElementById("f-intent");
  if (s && p && s.querySelector('option[value="' + p + '"]')) s.value = p;
})();
