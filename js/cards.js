/* 피드·팔로우·탐색 세 탭이 같이 쓰는 브라우저용 코드.
   - 이슈 카드 만들기(제목 강조, 분야 아이콘, 라벨, 출처 줄)
   - 데이터 읽기, 하단 탭바, 헤더의 마이페이지 아이콘
   세 화면에 같은 코드를 복사해 두면 하나만 고치고 나머지를 빠뜨리기 쉬워서 한 곳에 모았다.
   각 화면의 <script>보다 먼저 일반 <script src>로 불러온다. */
(function () {
  var PROFILE_KEY = 'briefit.profile';   // js/profile.js와 같은 키
  var FOLLOWS_KEY = 'briefit.follows';   // issue.html이 저장하는 팔로우 목록. 여기서는 읽기만 한다
  var MY_PAGE = 'my.html';
  // 마이페이지를 열기 직전의 탭. 수정 모드를 다녀오면 브라우저 기록에 온보딩 화면이 쌓여
  // "한 단계 뒤로"로는 원래 탭에 못 돌아가므로, 들어갈 때 적어 두고 ‹가 이 값을 쓴다
  var MY_RETURN_KEY = 'briefit.myReturn';

  // 이슈 상세 화면 주소는 여기 한 곳에서만 만든다 (issue.html은 주소를 읽기만 한다)
  function issueUrl(id) { return 'issue.html?id=' + encodeURIComponent(id); }

  // 분야 아이콘. 우리가 직접 쓴 고정 SVG 조각이라 innerHTML을 써도 안전하다 (데이터가 섞이지 않는다).
  // stroke="currentColor"로 그려서 CSS의 분야 색이 그대로 선 색이 된다.
  var FIELD_ICONS = {
    finance: '<polyline points="3 17 9 11 13 15 21 7"/><polyline points="15 7 21 7 21 13"/>',
    realestate: '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M10 21v-4h4v4"/>',
    'robot-ai': '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="10" y="10" width="4" height="4"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    industry: '<circle cx="12" cy="12" r="3"/><circle cx="12" cy="12" r="7"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
    'science-env': '<path d="M20 4C10 4 5 9 5 15a5 5 0 0 0 5 5c6 0 10-5 10-16z"/><path d="M5 20c2-5 5-8 9-10"/>',
    humanities: '<path d="M4 19V5a2 2 0 0 1 2-2h14v14H6a2 2 0 0 0-2 2a2 2 0 0 0 2 2h14"/><path d="M9 7h6"/>'
  };

  // 탭바·헤더 아이콘. 분야 아이콘과 같은 선 굵기(1.8)로 그려 한 앱처럼 보이게 한다
  var NAV_ICONS = {
    feed: '<rect x="4" y="4" width="16" height="16" rx="2"/><path d="M8 9h8M8 13h8M8 17h5"/>',
    follow: '<path d="M6 3h12v18l-6-4-6 4z"/>',
    explore: '<circle cx="12" cy="12" r="9"/><polygon points="15.5 8.5 13.5 13.5 8.5 15.5 10.5 10.5"/>',
    my: '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>'
  };

  // 하단 탭 3개. 순서와 이름은 여기 한 곳에서만 정한다
  var TABS = [
    { id: 'feed', label: '피드', href: 'index.html' },
    { id: 'follow', label: '팔로우', href: 'follow.html' },
    { id: 'explore', label: '탐색', href: 'explore.html' }
  ];

  /* ───── 데이터 읽기 ───── */
  // fetch는 파일을 읽어 오는 명령이다. 파일을 더블클릭으로 열면 브라우저가 막으므로 로컬 서버로 열어야 한다.
  // fresh: 자주 바뀌는 파일(articles.json)은 브라우저가 예전 사본을 쓰지 않고 서버에 "바뀌었나?"를 먼저 묻게 한다.
  // GitHub Pages는 파일을 10분쯤 기억해 두라고 알려 주기 때문에, 이게 없으면 새 기사가 늦게 보인다
  function load(name, fresh) {
    return fetch('data/' + name + '.json', fresh ? { cache: 'no-cache' } : undefined)
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); });
  }

  function readProfile() {
    try {
      var profile = JSON.parse(localStorage.getItem(PROFILE_KEY));
      return profile && Array.isArray(profile.interests) ? profile : null;
    } catch (e) { return null; }
  }

  // 팔로우한 이슈 id 모음. 저장소를 못 쓰거나 값이 망가졌으면 빈 모음으로 본다
  function readFollowIds() {
    try {
      var list = JSON.parse(localStorage.getItem(FOLLOWS_KEY));
      return new Set(Array.isArray(list) ? list.filter(function (f) { return f && typeof f.id === 'string'; }).map(function (f) { return f.id; }) : []);
    } catch (e) { return new Set(); }
  }

  // 카드 라벨에 쓰는 이름표. 토픽 이름은 분야와 상관없이 id로 찾는다(토픽 id에 분야 이름이 들어 있어 겹치지 않는다)
  function labelMaps(fields, topicsByField) {
    var fieldLabels = {}, topicLabels = {};
    fields.forEach(function (f) { fieldLabels[f.id] = f.label; });
    Object.keys(topicsByField).forEach(function (k) { topicsByField[k].forEach(function (t) { topicLabels[t.id] = t.label; }); });
    return { fieldLabels: fieldLabels, topicLabels: topicLabels };
  }

  function byLatest(a, b) { return new Date(b.publishedAt) - new Date(a.publishedAt); }   // 최신순 하나만

  /* ───── 화면 조각 (데이터는 항상 textContent로 넣는다) ───── */
  function el(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  // 제목을 "일반 글자 / 강조 글자" 조각으로 나눠 조립한다. innerHTML에 데이터를 넣지 않으므로
  // 제목에 < > 가 있어도 그냥 글자로 보인다.
  function buildTitle(parent, title, highlights) {
    var ranges = [];
    (Array.isArray(highlights) ? highlights : []).forEach(function (word) {
      var start = typeof word === 'string' && word ? title.indexOf(word) : -1;
      if (start >= 0) ranges.push([start, start + word.length]);
    });
    ranges.sort(function (a, b) { return a[0] - b[0]; });
    var pos = 0;
    ranges.forEach(function (range) {
      if (range[0] < pos) return;                 // 앞 강조와 겹치면 건너뛴다
      if (range[0] > pos) parent.append(title.slice(pos, range[0]));
      parent.append(el('strong', 'hl', title.slice(range[0], range[1])));
      pos = range[1];
    });
    if (pos < title.length) parent.append(title.slice(pos));
  }

  function formatDate(iso) {
    var d = new Date(iso);
    return (d.getMonth() + 1) + '.' + d.getDate();
  }

  function buildMeta(item) {
    var meta = el('div', 'meta');
    meta.append(el('span', '', '출처 ' + item.sources.length + '곳 · ' + formatDate(item.publishedAt)));
    if (item.isSample) meta.append(el('span', 'sample', '샘플'));
    return meta;
  }

  // "분야 이름 · 토픽" 라벨. 토픽이 없는 이슈는 분야 이름만 보여 준다.
  function buildLabel(item, labels) {
    var topicLabel = (item.topics || []).map(function (id) { return labels.topicLabels[id]; }).find(Boolean);
    var fieldLabel = labels.fieldLabels[item.field] || item.field;
    return topicLabel ? fieldLabel + ' · ' + topicLabel : fieldLabel;
  }

  function svgIcon(paths) {
    var svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('fill', 'none');
    svg.setAttribute('stroke', 'currentColor');
    svg.setAttribute('stroke-width', '1.8');
    svg.setAttribute('stroke-linecap', 'round');
    svg.setAttribute('stroke-linejoin', 'round');
    svg.setAttribute('aria-hidden', 'true');
    svg.innerHTML = paths || '';
    return svg;
  }

  function buildIcon(fieldId) { return svgIcon(FIELD_ICONS[fieldId]); }

  // 분야 색 아이콘 타일 (피드 카드·탐색 분야 카드 공통)
  function buildTile(fieldId) {
    var tile = el('div', 'tile');
    tile.append(buildIcon(fieldId));
    return tile;
  }

  function buildCard(item, labels) {
    var a = el('a', 'card');
    a.href = issueUrl(item.id);
    a.dataset.field = item.field;
    var text = el('div', 'text');
    var h3 = el('h3');
    buildTitle(h3, item.title, item.highlights);
    text.append(el('div', 'label', buildLabel(item, labels)), h3, buildMeta(item));
    a.append(text, buildTile(item.field));
    return a;
  }

  function buildList(items, labels) {
    var list = el('div', 'list');
    items.forEach(function (item) { list.append(buildCard(item, labels)); });
    return list;
  }

  // 빈 상태 문장. 제목(strong)이 없으면 설명 한 줄만 보여 준다
  function buildEmpty(title, text) {
    var box = el('div', 'empty');
    if (title) box.append(el('strong', '', title));
    box.append(el('p', '', text));
    return box;
  }

  /* ───── 새로 들어온 기사(RSS) 카드 ───── */
  // "3시간 전"처럼 지금과의 차이로 보여 준다. 7일까지만 보관하므로 그보다 오래된 표시는 필요 없다
  function relativeTime(iso, now) {
    var diff = Math.max(0, (now || Date.now()) - new Date(iso).getTime());
    var min = Math.floor(diff / 60000);
    if (min < 1) return '방금';
    if (min < 60) return min + '분 전';
    var hour = Math.floor(min / 60);
    if (hour < 24) return hour + '시간 전';
    return Math.floor(hour / 24) + '일 전';
  }

  function pad2(n) { return (n < 10 ? '0' : '') + n; }

  // 마지막 갱신 시각: "11월 23일 07:02" (보는 사람의 기기 시각 기준)
  function formatDateTime(iso) {
    var d = new Date(iso);
    if (isNaN(d)) return '';
    return (d.getMonth() + 1) + '월 ' + d.getDate() + '일 ' + pad2(d.getHours()) + ':' + pad2(d.getMinutes());
  }

  // AI 요약이 붙은 기사(scripts/summarize.py가 만든 ai 칸)인지. 모양이 망가졌으면 요약 없는 기사로 본다
  function hasAiSummary(article) {
    return !!(article.ai && typeof article.ai.title === 'string' && Array.isArray(article.ai.brief) && article.ai.brief.length);
  }

  // 화면에 쓸 기사 제목. 영문 기사는 AI가 만든 한국어 제목을 쓰고 원제목은 작게 따로 보여 준다.
  // 국문 기사는 매체가 붙인 원제목을 그대로 쓴다(출처와 같은 제목이어야 원문을 찾기 쉽다)
  function articleTitle(article) {
    return article.lang === 'en' && hasAiSummary(article) ? article.ai.title : article.title;
  }

  function articleUrl(id) { return 'issue.html?article=' + encodeURIComponent(id); }

  // 자동 수집 소스(data/sources.json)가 하나라도 있는 분야 id 모음.
  // 소스가 없는 분야는 "기사가 없다"가 아니라 "수집 준비 중"이라고 보여 줘야 해서 피드·탐색이 같이 쓴다.
  // sources.json을 못 읽었으면(null) 모든 분야를 준비된 것으로 본다(잘못된 "준비 중" 표시를 막으려고)
  function sourceFields(sourcesData) {
    if (!sourcesData || !Array.isArray(sourcesData.sources)) return null;
    return new Set(sourcesData.sources.map(function (s) { return s && s.field; }).filter(Boolean));
  }
  function isFieldReady(ready, fieldId) { return !ready || ready.has(fieldId); }

  // 기사 카드: 분야 → 제목 → 출처 · 상대 시간. 이슈와 달리 아이콘 타일이 없다.
  // AI 요약이 있으면 이슈 상세와 같은 모양의 요약 화면으로, 없으면 원문을 새 탭으로 연다.
  // 원문은 http(s) 주소만 링크로 만든다(javascript: 같은 주소를 막기 위해)
  function buildArticleCard(article, labels, now) {
    var summarized = hasAiSummary(article);
    var safe = /^https?:\/\//.test(article.link || '');
    var a = el(summarized || safe ? 'a' : 'div', 'card article');
    if (summarized) {
      a.href = articleUrl(article.id);
    } else if (safe) {
      a.href = article.link;
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
    }
    a.dataset.field = article.field;
    a.dataset.articleId = article.id;   // 나중에 "무엇을 눌렀는지" 기록할 때 쓸 표시. 지금은 기록하지 않는다
    var text = el('div', 'text');
    var meta = el('div', 'meta');
    meta.append(el('span', '', article.source + ' · ' + relativeTime(article.publishedAt, now)));
    if (article.lang === 'en') meta.append(el('span', 'sample', '영문'));
    // 누르면 원문이 아니라 요약이 열린다는 것을 미리 알려 준다
    if (summarized) meta.append(el('span', 'sample', 'AI 요약'));
    var label = el('div', 'label', labels.fieldLabels[article.field] || article.field);
    text.append(label, el('h3', '', articleTitle(article)));
    if (article.lang === 'en' && summarized) text.append(el('p', 'original', article.title));
    text.append(meta);
    a.append(text);
    return a;
  }

  /* ───── 하단 탭바 + 헤더의 마이페이지 아이콘 ───── */
  // current: 지금 화면의 탭 id. 탭은 화면을 옮기는 것이라 버튼이 아닌 링크로 만든다
  function renderTabbar(current) {
    var nav = document.getElementById('tabbar');
    if (!nav) return;
    nav.replaceChildren();
    TABS.forEach(function (tab) {
      var a = el('a', 'tab');
      a.href = tab.href;
      a.dataset.tab = tab.id;   // 나중에 "어느 탭을 눌렀는지" 기록할 때 쓸 표시. 지금은 기록하지 않는다
      if (tab.id === current) a.setAttribute('aria-current', 'page');
      a.append(svgIcon(NAV_ICONS[tab.id]), el('span', '', tab.label));
      nav.append(a);
    });
  }

  // 헤더 오른쪽 사람 아이콘. 누르는 순간 지금 주소를 적어 두어 마이의 ‹가 이 화면으로 돌아오게 한다
  function renderMyLink() {
    var slot = document.getElementById('my-link');
    if (!slot) return;
    var a = el('a', 'my-link');
    a.href = MY_PAGE;
    a.setAttribute('aria-label', '마이페이지');
    a.append(svgIcon(NAV_ICONS.my));
    a.addEventListener('click', function () {
      try { sessionStorage.setItem(MY_RETURN_KEY, location.pathname.split('/').pop() + location.search); } catch (e) {}
    });
    slot.replaceChildren(a);
  }

  // 마이의 ‹가 돌아갈 곳. 적어 둔 값이 우리 탭 화면일 때만 쓰고, 없거나 이상하면 피드로 간다
  function myReturnUrl() {
    var saved = '';
    try { saved = sessionStorage.getItem(MY_RETURN_KEY) || ''; } catch (e) {}
    return /^(index|follow|explore)\.html(\?[\w=&%.-]*)?$/.test(saved) ? saved : 'index.html';
  }

  window.BriefItCards = {
    load: load, readProfile: readProfile, readFollowIds: readFollowIds, labelMaps: labelMaps, byLatest: byLatest,
    sourceFields: sourceFields, isFieldReady: isFieldReady,
    el: el, buildCard: buildCard, buildArticleCard: buildArticleCard, hasAiSummary: hasAiSummary, articleTitle: articleTitle, formatDateTime: formatDateTime, buildList: buildList, buildTile: buildTile, buildEmpty: buildEmpty,
    renderTabbar: renderTabbar, renderMyLink: renderMyLink, myReturnUrl: myReturnUrl, issueUrl: issueUrl
  };
})();
