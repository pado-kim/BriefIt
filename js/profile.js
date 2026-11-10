/* 프로필 확인과 화면 입구 검사(가드)를 한 곳에 모은 파일.
   각 화면의 <head>에서 일반 <script src>로 불러온다. defer/module을 붙이지 않는 이유는
   본문이 그려지기 전에 실행되어야, 이동할 화면이 잠깐 보이는 깜빡임이 없기 때문이다. */
(function () {
  var PROFILE_KEY = 'briefit.profile';           // 온보딩을 끝내면 만들어지는 최종 프로필
  var DRAFT_KEY = 'briefit_onboarding_draft';    // 온보딩 중에만 쓰는 임시 저장
  // 관심사 수정 중에만 쓰는 임시 저장. 처음 온보딩의 임시값과 섞이지 않게 키를 따로 둔다
  var EDIT_DRAFT_KEY = 'briefit_edit_draft';
  var HOME = 'index.html';
  var START = 'onboarding.html';
  // 관심사 수정의 출발점이자 돌아올 곳: 마이페이지(헤더의 사람 아이콘으로 들어가는 화면)
  var INTERESTS = 'my.html';

  // 수정 모드는 주소의 ?mode=edit 하나로만 판단한다. 저장값으로 판단하면 수정하다 나간 흔적 때문에
  // 처음 온보딩까지 수정 모드로 열릴 수 있어서다
  function isEdit() {
    return new URLSearchParams(location.search).get('mode') === 'edit';
  }

  function draftKey() { return isEdit() ? EDIT_DRAFT_KEY : DRAFT_KEY; }

  // 온보딩 단계 사이를 오갈 때 수정 모드 표시를 잃지 않게 주소를 만든다
  function pageUrl(page) { return isEdit() ? page + '?mode=edit' : page; }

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

  function hasDraftFields(key) {
    var draft = read(key);
    return !!draft && Array.isArray(draft.fields) && draft.fields.length > 0;
  }

  // 지금 프로필을 온보딩 임시값 모양({fields, topics, levels, reasons})으로 옮겨 수정 임시값을 새로 만든다.
  // 프로필은 읽기만 한다. 같은 분야가 두 번 있으면 첫 항목만 쓴다
  function seedEditDraft() {
    var profile = read(PROFILE_KEY);
    var draft = { fields: [], topics: {}, levels: {}, reasons: {} };
    (profile && Array.isArray(profile.interests) ? profile.interests : []).forEach(function (i) {
      if (!i || typeof i.field !== 'string' || draft.fields.indexOf(i.field) >= 0) return;
      draft.fields.push(i.field);
      draft.topics[i.field] = Array.isArray(i.topics) ? i.topics.slice() : [];
      if (typeof i.level === 'string') draft.levels[i.field] = i.level;
      draft.reasons[i.field] = Array.isArray(i.reasons) ? i.reasons.slice() : [];
    });
    try { localStorage.setItem(EDIT_DRAFT_KEY, JSON.stringify(draft)); } catch (e) {}
  }

  // "관심사 수정하기"를 누를 때마다 지금 프로필로 새로 채운다. 예전에 수정하다 나간 값이 섞이지 않게 하려는 것
  function startEdit() {
    seedEditDraft();
    location.href = START + '?mode=edit';
  }

  // 탐색의 "+ 추가": 지금 프로필로 임시값을 채운 뒤 분야 id 하나만 더해 1단계에서 미리 선택되게 한다.
  // 토픽·이해도·이유는 비워 둔다(수정 모드에서 사용자가 직접 고른다). 프로필은 저장할 때까지 바뀌지 않는다
  function startEditWithField(fieldId) {
    seedEditDraft();
    try {
      var draft = JSON.parse(localStorage.getItem(EDIT_DRAFT_KEY));
      if (draft && Array.isArray(draft.fields) && draft.fields.indexOf(fieldId) < 0) {
        draft.fields.push(fieldId);
        localStorage.setItem(EDIT_DRAFT_KEY, JSON.stringify(draft));
      }
    } catch (e) {}
    location.href = START + '?mode=edit';
  }

  // 취소: 임시값만 지우고 마이페이지로 돌아간다. 프로필은 건드리지 않는다.
  // replace로 가서 뒤로 가기를 눌러도 수정 화면으로 다시 들어오지 않게 한다
  function cancelEdit() {
    try { localStorage.removeItem(EDIT_DRAFT_KEY); } catch (e) {}
    window.BriefItRedirecting = true;
    location.replace(INTERESTS);
  }

  function reset() {
    try {
      localStorage.removeItem(PROFILE_KEY);
      localStorage.removeItem(DRAFT_KEY);
      // 프로필이 없으면 수정할 대상도 없으니 수정 임시값도 같이 지운다. 팔로우(briefit.follows)는 프로필과 따로라 남긴다
      localStorage.removeItem(EDIT_DRAFT_KEY);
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
    // 수정 모드: 프로필이 있어야 들어올 수 있다(고칠 대상이 없으면 처음 온보딩으로).
    // 1단계에 임시값 없이 바로 들어오면 프로필로 채우고, 2~4단계에 임시값이 없으면 마이페이지로 돌려보낸다
    if (isEdit() && (kind === 'start' || kind === 'step')) {
      if (!hasProfile()) go(START);
      else if (!hasDraftFields(EDIT_DRAFT_KEY)) {
        if (kind === 'start') seedEditDraft(); else go(INTERESTS);
      }
      return;
    }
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
      else if (!hasDraftFields(DRAFT_KEY)) go(START);
    } else if (kind === 'app') {
      if (!hasProfile()) go(START);
    }
  }

  window.BriefItProfile = {
    hasProfile: hasProfile, reset: reset, guard: guard,
    isEdit: isEdit, draftKey: draftKey, pageUrl: pageUrl, startEdit: startEdit, startEditWithField: startEditWithField, cancelEdit: cancelEdit,
    PROFILE_KEY: PROFILE_KEY, INTERESTS: INTERESTS
  };
})();
