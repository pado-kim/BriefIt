/* 프로필 확인과 화면 입구 검사(가드)를 한 곳에 모은 파일.
   각 화면의 <head>에서 일반 <script src>로 불러온다. defer/module을 붙이지 않는 이유는
   본문이 그려지기 전에 실행되어야, 이동할 화면이 잠깐 보이는 깜빡임이 없기 때문이다. */
(function () {
  var PROFILE_KEY = 'briefit.profile';           // 온보딩을 끝내면 만들어지는 최종 프로필
  var DRAFT_KEY = 'briefit_onboarding_draft';    // 온보딩 중에만 쓰는 임시 저장
  var HOME = 'index.html';
  var START = 'onboarding.html';

  function read(key) {
    try {
      var value = JSON.parse(localStorage.getItem(key));
      return value && typeof value === 'object' ? value : null;
    } catch (e) {
      return null;
    }
  }

  // 키가 있는지만 보지 않고 모양까지 본다. 예전 시험 데이터나 깨진 값을 "프로필 있음"으로 오해하면
  // index.html과 온보딩이 서로를 "없다/있다"로 판단해 계속 튕겨 보내는 무한 이동이 생길 수 있어서,
  // 모든 화면이 이 함수 하나로 같은 판단을 하게 한다.
  function hasProfile() {
    var profile = read(PROFILE_KEY);
    return !!profile && Array.isArray(profile.interests);
  }

  function hasDraftFields() {
    var draft = read(DRAFT_KEY);
    return !!draft && Array.isArray(draft.fields) && draft.fields.length > 0;
  }

  function reset() {
    try {
      localStorage.removeItem(PROFILE_KEY);
      localStorage.removeItem(DRAFT_KEY);
    } catch (e) {}
  }

  // 자동 이동은 replace로 한다. href로 가면 뒤로가기를 눌렀을 때 방금 튕겨 나온 화면으로 돌아와
  // 다시 튕겨 나가는 함정에 빠지기 때문이다.
  function go(page) {
    // splash.js가 "떠나는 화면"에서 스플래시를 시작하지 않도록 알린다.
    window.BriefItRedirecting = true;
    location.replace(page);
  }

  // kind: 'start'(onboarding.html) / 'step'(2~4단계) / 'app'(index.html)
  function guard(kind) {
    if (kind === 'start') {
      // reset이 "프로필이 있으면 이동"보다 먼저여야 한다. 안 그러면 초기화하러 왔다가 index.html로 튕긴다.
      if (new URLSearchParams(location.search).get('reset') === '1') {
        reset();
        // 주소에 ?reset=1이 남아 있으면 1단계에서 새로고침할 때마다 고른 분야가 또 지워진다.
        history.replaceState(null, '', location.pathname);
        return;
      }
      if (hasProfile()) go(HOME);
    } else if (kind === 'step') {
      if (hasProfile()) go(HOME);
      else if (!hasDraftFields()) go(START);
    } else if (kind === 'app') {
      if (!hasProfile()) go(START);
    }
  }

  window.BriefItProfile = { hasProfile: hasProfile, reset: reset, guard: guard };
})();
