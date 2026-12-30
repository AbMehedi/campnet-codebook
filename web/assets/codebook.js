// Everything here is a convenience: without it, every link still leads to the right text.
// Pages change without a reload, so whatever depends on the page is looked up again in page().
{
  const $ = (s, from = document) => from.querySelector(s)
  const store = (key, value) => {
    try { return value === undefined ? localStorage[key] : (localStorage[key] = value) } catch { }
  }
  const root = document.documentElement, lang = root.lang
  const base = new URL(JSON.parse($("#__config").textContent).base + "/", location.href).href
  const phone = matchMedia("(max-width: 599.98px)"), stacked = matchMedia("(max-width: 959.98px)")
  let bench, main, side, divider, menu

  // Addresses from the first version of this page, such as #SM and #learn
  const old = { learn: "learn/", fix: "image-text/", about: "about/", join: "join/", label: "label/" }
  for (const id of ["LL", "NC", "SM", "FP", "EM", "FW", "DO", "TE", "OTHER", "NONE"]) old[id] = `label/${id}/`
  const hash = location.hash.slice(1)
  if ($(".cb-lead") && lang === "en") {
    const from = document.referrer.startsWith(location.href.split("#")[0])
    const to = store("cbLang") === "bn" && !from ? "bn/" : ""
    if (to || old[hash]) location.replace(to + (old[hash] || ""))
  }
  if ($(".cb-lead") && lang === "bn" && old[hash]) location.replace(old[hash])

  // Zensical draws the search panel see-through, with tight letters. Make it solid and readable in Bangla.
  const solid = () => {
    const host = [...document.body.children].find(x => x.shadowRoot)
    if (!host) return false
    const style = document.createElement("style")
    style.textContent = "* { --alpha-light: 1 !important; --letter-spacing: 0 !important; letter-spacing: 0 !important }"
    host.shadowRoot.append(style)
    return true
  }
  if (!solid()) new MutationObserver((_, watch) => solid() && watch.disconnect()).observe(document.body, { childList: true })

  // Rules open beside the label, which stays where it is
  const sheet = on => {
    bench.classList.toggle("cb-sheet", on)
    if (on) side.focus({ preventScroll: true })
  }
  const show = id => {
    const target = id && document.getElementById(id)
    if (!target || !side?.contains(target)) return false
    for (const x of document.querySelectorAll(".cb-hit")) x.classList.remove("cb-hit")
    target.open = true
    target.classList.add("cb-hit")
    if (phone.matches && bench.classList.contains("cb-label")) sheet(true)
    const top = target.getBoundingClientRect().top - side.getBoundingClientRect().top
    if (phone.matches && !bench.classList.contains("cb-label")) target.scrollIntoView()
    else side.scrollTop += top - (phone.matches ? 52 : 12)
    return true
  }
  const follow = () => { if (!show(location.hash.slice(1)) && bench) sheet(false) }

  // The divider: drag it, or focus it and use the arrow keys. Its place is kept on <html>, which outlives a page.
  const key = () => stacked.matches ? "cbSplitRows" : "cbSplitColumns"
  const set = value => {
    const v = Math.round(Math.min(75, Math.max(25, value)))
    root.style.setProperty(stacked.matches ? "--split-rows" : "--split-columns", v + "%")
    divider?.setAttribute("aria-valuenow", v)
    return v
  }
  const arrange = () => {
    divider?.setAttribute("aria-orientation", stacked.matches ? "horizontal" : "vertical")
    set(Number(store(key())) || (stacked.matches ? 45 : 50))
  }
  stacked.addEventListener("change", arrange)
  const divide = () => {
    divider.setAttribute("aria-valuemin", 25)
    divider.setAttribute("aria-valuemax", 75)
    arrange()
    divider.addEventListener("pointerdown", event => {
      divider.setPointerCapture(event.pointerId)
      divider.classList.add("cb-drag")
      event.preventDefault()
    })
    divider.addEventListener("pointermove", event => {
      if (!divider.hasPointerCapture(event.pointerId)) return
      const box = bench.getBoundingClientRect(), from = main.getBoundingClientRect()
      store(key(), set(stacked.matches ? (event.clientY - from.top) / box.height * 100 : (event.clientX - from.left) / box.width * 100))
    })
    divider.addEventListener("lostpointercapture", () => divider.classList.remove("cb-drag"))
    divider.addEventListener("keydown", event => {
      const step = { ArrowUp: -5, ArrowLeft: -5, ArrowDown: 5, ArrowRight: 5 }[event.key]
      if (!step) return
      event.preventDefault()
      store(key(), set(Number(divider.getAttribute("aria-valuenow")) + step))
    })
  }

  // Where each page was left, for the back and forward buttons
  const left = new Map()
  let path = location.pathname, menuTop = 0, menuHeight = "", back = false
  const keep = () => {
    if (menu) { menuTop = menu.scrollTop; menuHeight = menu.style.height }
    if (bench) left.set(path, { open: opened(), main: main.scrollTop, side: side.scrollTop })
  }
  const opened = () => [...side.querySelectorAll("details[open]")].map(x => x.id)
  const restore = place => {
    for (const x of side.querySelectorAll("details")) x.open = place.open.includes(x.id)
    main.scrollTop = place.main; side.scrollTop = place.side
  }
  document.addEventListener("scroll", keep, { capture: true, passive: true })

  const page = first => {
    bench = $(".cb-bench"); main = $(".cb-main"); side = $(".cb-side"); divider = $(".cb-divider")
    menu = $(".md-sidebar--primary .md-sidebar__scrollwrap")
    if (divider) divide()
    if (first) return
    path = location.pathname
    // The menu stays where it was, and moves only if the current page is out of sight
    if (menu) {
      menu.scrollTo = () => { }  // Zensical would centre the current page, which moves the whole list
      menu.style.height = menuHeight  // Zensical sets it a moment later; without it the list cannot be scrolled yet
      menu.scrollTop = menuTop
      const here = [...menu.querySelectorAll("a.md-nav__link--active")].find(x => x.checkVisibility())?.getBoundingClientRect(), box = menu.getBoundingClientRect()
      if (here && here.top < box.top) menu.scrollTop -= box.top - here.top + 40
      else if (here && here.bottom > box.bottom) menu.scrollTop += here.bottom - box.bottom + 40
    }
    // The header stays too, so its language link has to follow the page
    const other = $(".cb-langs a")
    if (other) other.href = new URL(lang === "en" ? "bn/" : "../", base).href + location.href.split(/[?#]/)[0].slice(base.length)
    if (bench && back && left.has(path)) restore(left.get(path))
    else if (bench) show(location.hash.slice(1))
    back = false
    // Reading and the Tab key go on from the new text, not from the top of the window
    if (document.activeElement === document.body) {
      const text = main || $(".md-content h1")
      if (text) { text.tabIndex = -1; text.focus({ preventScroll: true }) }
    }
  }
  page(true)
  // Runs before the new page is painted, so nothing is seen to move
  new MutationObserver(() => {
    if ($("[data-md-component=container]") === shell) return
    shell = $("[data-md-component=container]")
    root.classList.add("cb-moved")
    page()
  }).observe(document.body, { childList: true })
  let shell = $("[data-md-component=container]")

  addEventListener("hashchange", follow)
  addEventListener("popstate", () => { back = true; if (location.pathname === path) { back = false; follow() } })

  document.addEventListener("click", event => {
    const link = event.target.closest("a, button")
    if (!link) return
    if (link.matches(".cb-find")) $(".md-search__button").click()
    else if (link.closest(".cb-close")) { sheet(false); main.focus({ preventScroll: true }) }
    else if (link.closest(".cb-langs")) {
      // Same page, same place, other language
      store("cbLang", link.lang)
      sessionStorage.cbPlace = JSON.stringify({ open: bench ? opened() : [], main: main?.scrollTop, side: side?.scrollTop, page: scrollY / document.body.scrollHeight })
      link.hash = location.hash
    } else if (link.hash && link.pathname === location.pathname) setTimeout(() => bench && show(link.hash.slice(1)))
    else keep()
  })
  // Before Zensical sees it: to Zensical this button is a link to another place on the page
  document.addEventListener("click", event => {
    if (!event.target.closest(".cb-open")) return
    event.preventDefault()
    event.stopPropagation()
    sheet(!bench.classList.contains("cb-sheet"))
  }, { capture: true })
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && bench?.classList.contains("cb-sheet")) { sheet(false); $(".cb-open").focus() }
  })

  let place
  try { place = JSON.parse(sessionStorage.cbPlace); delete sessionStorage.cbPlace } catch { }
  if (place && bench) restore(place)
  else if (place) scrollTo(0, place.page * document.body.scrollHeight)
  else if (bench && hash) show(hash)
}
