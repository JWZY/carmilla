'use strict';

// The release and design discussion are independent of the historical inventory.
(() => {
  const escape = value => String(value).replace(/[&<>"']/g, char => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
  }[char]));
  const list = values => `<ul>${values.map(value => `<li>${escape(value)}</li>`).join('')}</ul>`;
  const targetIds = ['direction-content', 'release-content', 'discussion-content'];

  function direction(data) {
    document.querySelector('#direction-title').textContent = data.thesis;
    document.querySelector('#direction .lede').textContent = data.framing;
    return `<p class="context-boundary">The author’s working assessment · 28 November 2026. The curve below is qualitative, not measured DPS.</p>
      <p class="map-note"><strong>Current build baseline:</strong> DEFENSE + ULTIMATE <strong>10/10</strong>, SPECIAL <strong>8/10</strong>, POWER <strong>4/10</strong>, in the author’s assessment. Bat Master remains the preferred starter across all three paths. <a href="#builds">See the pictured talents and today’s preferred choices →</a></p>
      <div class="power-curve" aria-label="Qualitative power curve">${data.curve.map(item => `<article><p class="curve-stage">${escape(item.stage)}</p><h2>${escape(item.assessment)}</h2><p>${escape(item.detail)}</p></article>`).join('')}</div>
      <section class="direction-section" aria-labelledby="goals-title"><p class="eyebrow">What this rework should achieve</p><h2 id="goals-title">Four goals to judge changes against.</h2><ol class="design-goals">${data.goals.map((goal, index) => `<li><span aria-hidden="true">0${index + 1}</span><div><h3>${escape(goal.title)}</h3><p>${escape(goal.text)}</p></div></li>`).join('')}</ol></section>
      <section class="identity-columns direction-section" aria-label="Identity and deliberate limits"><div><h2>Keep the identity.</h2>${list(data.identity)}</div><div><h2>Keep the limitations.</h2>${list(data.constraints)}</div></section>
      <aside class="direction-question"><p class="eyebrow">The central tension</p><h2>Fix the combo without losing the talent.</h2><p>Cruel Strike can feel underwhelming alone while becoming an outlier with Mass Punishment. The discussion points to damage multiplication, finisher access, area coverage and mobility; the contribution of each still needs separating.</p><a class="text-link" href="#feedback">Read the reports and the open questions →</a></aside>
      <section class="direction-section"><p class="eyebrow">29 November / Next release candidate</p><h2>Lower the peak. Improve the resource loops.</h2><p>${escape(data.proposalReview.keep)}</p>${list(data.proposalReview.changes.map(change => `${change.name}: ${change.proposal}`))}<p>${escape(data.proposalReview.assessment)} Life Tap and Blood Rage are alternative starters, so their benefits do not normally stack in one run.</p><p class="small">${escape(data.proposalReview.status)}</p><a class="text-link" href="#design-rubric">Read the updated rubric →</a></section>
      <section class="direction-section"><p class="eyebrow">The author’s design reasoning</p><h2>Fewer required ingredients for POWER.</h2>${data.designReasoning.map(item => `<article><h3>${escape(item.name)}</h3><p>${escape(item.detail)}</p></article>`).join('')}<p class="map-note">Expected benefit: smoother midgame builds without flat universal modifiers. The new resource mechanics still need playtesting, especially isolated bosses, incomplete drafts and gains to the already-strong DEFENSE route.</p></section>
      <div class="context-next"><a href="#review">Current release · ${escape(data.release.version)} →</a><a href="#feedback">Community ideas · ${data.themes.reduce((count, theme) => count + theme.ideas.length, 0)} entries →</a></div>`;
  }

  function release(data) {
    const current = data.release;
    const candidate = data.candidate;
    return `<section class="direction-section"><p class="eyebrow">Prepared package / ${escape(candidate.version)}</p><h2>Packaged candidate. One follow-up unfinished.</h2><p class="context-boundary">${escape(candidate.status)}. ${escape(candidate.checks)}</p><p class="map-note"><strong>${escape(candidate.pending.title)}.</strong> ${escape(candidate.pending.detail)} <a href="${escape(candidate.pending.href)}">Implementation handoff →</a></p><div class="release-table-wrap"><table class="release-table"><caption>New in the 0.4.12 resource candidate</caption><thead><tr><th scope="col">Talent</th><th scope="col">Implemented behavior</th><th scope="col">Open checks / unfinished work</th></tr></thead><tbody>${candidate.changes.map(change => `<tr><th scope="row"><span class="${window.reworkFocus.has(change.name) ? 'rework-focus' : ''}">${escape(change.name)}</span></th><td>${escape(change.behavior)}</td><td>${escape(change.evidence)}</td></tr>`).join('')}</tbody></table></div><p>${escape(candidate.excluded)}</p><p><a href="releases/0.4.12-candidate.md">Package details and live checklist →</a> · <a href="#design-rubric">Updated rubric →</a></p></section>
      <h2>Published baseline · 0.4.11</h2><div class="release-heading"><strong>${escape(current.title)}</strong><span>${escape(current.date)}</span><a href="${escape(current.url)}" target="_blank" rel="noreferrer">Release & handoff ↗</a></div>
      <p class="context-boundary">${escape(current.boundary)} The 28 November archive revision applies Crimson and restores vanilla Blood Reserve. <a href="releases/0.4.11.md">Revision details and package checks</a>.</p>
      <div class="release-table-wrap"><table class="release-table"><caption>Current behavior, reversions and reported verification</caption><thead><tr><th scope="col">Ability / talent</th><th scope="col">Current behavior</th><th scope="col">What is established</th></tr></thead><tbody>${current.changes.map(change => `<tr><th scope="row"><span class="${window.reworkFocus.has(change.name) ? 'rework-focus' : ''}">${escape(change.name)}</span></th><td>${escape(change.behavior)}</td><td><strong class="release-state">${escape(change.status)}</strong>${escape(change.evidence)}</td></tr>`).join('')}</tbody></table></div>
      <details class="context-disclosure release-notes"><summary>Other release context</summary>${list(current.notes)}<p class="small">Pinned to <code>${escape(current.tag)}</code> · commit <code>${escape(current.commit.slice(0, 8))}</code>. <a href="${escape(current.snapshot)}">Saved release evidence</a>.</p></details>
      <p class="context-boundary">The talent comparison and tier board retain the game-reference ability buckets. They do not silently reclassify talents around this release.</p>`;
  }

  function discussion(data) {
    const combo = data.combo;
    return `<section class="combo-discussion" aria-labelledby="combo-title"><h2 id="combo-title">${escape(combo.title)}</h2><p class="combo-premise">${escape(combo.premise)}</p>
      <div class="player-reports">${combo.reports.map(report => `<article><p class="report-attribution">${escape(report.speaker)} <span>${escape(report.time)}</span></p><p>${escape(report.reading)}</p><details class="report-quote"><summary>Read the supplied message</summary><blockquote>${escape(report.quote)}</blockquote></details></article>`).join('')}</div>
      <div class="combo-questions"><h3>What the discussion leaves open</h3>${list(combo.questions)}</div><p class="context-boundary">${escape(combo.boundary)}</p></section>
      <section class="ideas-section" aria-labelledby="ideas-title"><p class="eyebrow">Community ideas / Current choices annotated</p><h2 id="ideas-title">Five themes, sixteen ideas.</h2><p>Alternatives stay separate. The 0.4.12 candidate includes the MP exception, Puncture’s kill-based BLOOD gain and Blood Reserve’s TRAIT reset. Life Tap → Boiling Blood remains an optional builder addition outside that ZIP; published gameplay remains 0.4.11.</p>
      ${data.themes.map((theme, index) => `<details class="idea-theme context-disclosure" ${index === 0 ? 'open' : ''}><summary><span><strong>${escape(theme.title)}</strong><small>${escape(theme.summary)}</small></span><span class="idea-count">${theme.ideas.length} ideas</span></summary><div>${theme.ideas.map(idea => `<article class="idea-row" id="idea-${escape(idea.id)}"><div class="idea-label"><h3>${escape(idea.title)}</h3><span class="idea-status">${escape(idea.status)}</span></div><div><p>${escape(idea.detail)}</p>${idea.note ? `<p class="idea-note">${escape(idea.note)}</p>` : ''}<p class="idea-goals">Relates to: ${idea.goals.map(escape).join(' · ')}</p><p class="idea-source">${escape(idea.source)}</p></div></article>`).join('')}</div></details>`).join('')}
      <p class="source-line">${escape(data.sourceNote)} Idea-to-goal links are editorial organization, not approved priorities. <a href="rework-context.json" download>Download the organized context</a>.</p></section>`;
  }

  async function initContext() {
    try {
      const response = await fetch('rework-context.json?v=reserve-readiness-handoff-20261130');
      if (!response.ok) throw new Error(`Context returned ${response.status}`);
      const data = await response.json();
      document.getElementById(targetIds[0]).innerHTML = direction(data);
      document.getElementById(targetIds[1]).innerHTML = release(data);
      document.getElementById(targetIds[2]).innerHTML = discussion(data);
    } catch (error) {
      for (const id of targetIds) {
        const message = document.createElement('p');
        message.setAttribute('role', 'alert');
        message.textContent = `This context could not load. Reload the page or read context.md. ${error.message}`;
        document.getElementById(id).replaceChildren(message);
      }
    }
  }
  initContext();
})();
