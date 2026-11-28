/* Read the original selection only. Native links own cross-edition navigation. */
function attachAtlasEditionNavigation({
  selectedTown = () => new URLSearchParams(location.hash.slice(1)).get('town'),
  hasTown = () => true,
} = {}) {
  const nav = document.querySelector('.atlas-site-navigation');
  const link = nav?.querySelector('[data-atlas-other-edition]');
  const target = link?.getAttribute('href');
  if (!['../primary/', '../young-explorers/'].includes(target)) return;
  const update = () => {
    const town = selectedTown();
    const href = typeof town === 'string' && /^\d{4}$/.test(town) && hasTown(town)
      ? target + '#town=' + encodeURIComponent(town) : target;
    if (link.getAttribute('href') !== href) link.setAttribute('href', href);
  };
  update();
  // Refresh before native activation, context menus and keyboard navigation.
  // No interception, persistent state, observer or change to the original route.
  for (const type of ['pointerdown', 'focusin', 'click']) nav.addEventListener(type, update);
  return selection => {
    selectedTown = selection.selectedTown;
    hasTown = selection.hasTown;
    update();
  };
}
