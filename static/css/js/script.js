$(document).ready(function () {
    // 1. Pencarian produk real-time (jika elemen ada di halaman)
    $("#inputPencarian").on("input", function () {
        const keyword = $(this).val().toLowerCase();
        $(".produk-item").each(function () {
            const nama = $(this).data("nama").toLowerCase();
            $(this).toggle(nama.includes(keyword));
        });
    });

    // 2. Toggle Mode Grid / List
    $("#btnToggle").on("click", function () {
        $("#daftarProduk").toggleClass("grid-view");
        $(this).text($("#daftarProduk").hasClass("grid-view") ? "Mode List" : "Mode Grid");
    });

    // 3. Toggle Mode Gelap (jQuery)
    $("#btnTema").on("click", function () {
        $("body").toggleClass("dark-mode");
    });
});