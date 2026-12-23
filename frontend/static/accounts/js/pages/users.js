const userSearch = document.getElementById("users-search");
const userRows = Array.from(document.querySelectorAll("[data-user-row]"));
const userCount = document.getElementById("users-count");
const noResultsRow = document.getElementById("users-no-results");
const userFootnote = document.querySelector("[data-users-footnote]");
const totalUsers = userRows.length;

userSearch.addEventListener("input", () => {
    const query = userSearch.value.trim().toLocaleLowerCase();
    let visibleUsers = 0;

    userRows.forEach((row) => {
        const matches = row.textContent.toLocaleLowerCase().includes(query);
        row.hidden = !matches;
        if (matches) visibleUsers += 1;
    });

    userCount.textContent = String(visibleUsers).padStart(2, "0");
    noResultsRow.hidden = visibleUsers !== 0 || totalUsers === 0;
    userFootnote.textContent =
        `Mostrando ${visibleUsers} de ${totalUsers} cuentas · ` +
        "La búsqueda y las acciones se conectan al flujo de usuarios.";
});
