// Everything here is a convenience: without it, every link still leads to the right text.
{
  const $ = (s, from = document) => from.querySelector(s)
  const store = (key, value) => {
    try { return value === undefined ? localStorage[key] : (localStorage[key] = value) } catch { }
  }
  const lang = document.documentElement.lang
  const bench = $(".cb-bench"), main = $(".cb-main"), side = $(".cb-side"), divider = $(".cb-divider")
  const phone = matchMedia("(max-width: 599.98px)"), stacked = matchMedia("(max-width: 959.98px)")

  // Addresses from the first version of this page, such as #SM and #learn
  const old = { learn: "learn/", fix: "image-text/", about: "about/", join: "join/", label: "label/" }
  for (const id of ["LL", "NC", "SM", "FP", "EM", "FW", "DO", "TE", "OTHER", "NONE"]) old[id] = `label/${id}/`
  const home = $(".cb-lead"), hash = location.hash.slice(1)
  if (home && lang === "en") {
    const from = document.referrer.startsWith(location.href.split("#")[0])
    const to = store("cbLang") === "bn" && !from ? "bn/" : ""
    if (to || old[hash]) location.replace(to + (old[hash] || ""))
  }
  if (home && lang === "bn" && old[hash]) location.replace(old[hash])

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
  addEventListener("hashchange", () => { if (!show(location.hash.slice(1)) && bench) sheet(false) })

  document.addEventListener("click", event => {
    const link = event.target.closest("a, button")
    if (!link) return
    if (link.matches(".cb-find")) $(".md-search__button").click()
    else if (link.closest(".cb-close")) { sheet(false); main.focus({ preventScroll: true }) }
    else if (link.matches(".cb-open")) { event.preventDefault(); sheet(!bench.classList.contains("cb-sheet")) }
    else if (link.closest(".cb-langs")) {
      // Same page, same place, other language
      store("cbLang", link.lang)
      const open = bench ? [...side.querySelectorAll("details[open]")].map(x => x.id) : []
      sessionStorage.cbPlace = JSON.stringify({ open, main: main?.scrollTop, side: side?.scrollTop, page: scrollY / document.body.scrollHeight })
      link.hash = location.hash
    } else if (bench && link.hash && link.pathname === location.pathname && link.hash === location.hash) show(link.hash.slice(1))
  })
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && bench?.classList.contains("cb-sheet")) { sheet(false); $(".cb-open").focus() }
  })

  let place
  try { place = JSON.parse(sessionStorage.cbPlace); delete sessionStorage.cbPlace } catch { }
  if (place && bench) {
    for (const x of side.querySelectorAll("details")) x.open = place.open.includes(x.id)
    main.scrollTop = place.main; side.scrollTop = place.side
  } else if (place) scrollTo(0, place.page * document.body.scrollHeight)
  else if (bench && hash) show(hash)

  // The divider: drag it, or focus it and use the arrow keys
  if (divider) {
    const set = value => {
      const v = Math.round(Math.min(75, Math.max(25, value)))
      bench.style.setProperty("--split", v + "%")
      divider.setAttribute("aria-valuenow", v)
      return v
    }
    const key = () => stacked.matches ? "cbSplitRows" : "cbSplitColumns"
    const arrange = () => {
      divider.setAttribute("aria-orientation", stacked.matches ? "horizontal" : "vertical")
      set(Number(store(key())) || (stacked.matches ? 45 : 50))
    }
    divider.setAttribute("aria-valuemin", 25)
    divider.setAttribute("aria-valuemax", 75)
    arrange()
    stacked.addEventListener("change", arrange)
    divider.addEventListener("pointerdown", event => {
      divider.setPointerCapture(event.pointerId)
      divider.classList.add("cb-drag")
      event.preventDefault()
    })
    divider.addEventListener("pointermove", event => {
      if (!divider.hasPointerCapture(event.pointerId)) return
      const box = bench.getBoundingClientRect()
      store(key(), set(stacked.matches ? (event.clientY - box.top) / box.height * 100 : (event.clientX - box.left) / box.width * 100))
    })
    divider.addEventListener("lostpointercapture", () => divider.classList.remove("cb-drag"))
    divider.addEventListener("keydown", event => {
      const step = { ArrowUp: -5, ArrowLeft: -5, ArrowDown: 5, ArrowRight: 5 }[event.key]
      if (!step) return
      event.preventDefault()
      store(key(), set(Number(divider.getAttribute("aria-valuenow")) + step))
    })
  }
}
