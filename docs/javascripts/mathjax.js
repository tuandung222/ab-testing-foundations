// MathJax tự dựng công thức một lần khi tải trang. Không gọi typesetPromise thêm,
// vì gọi hai lần làm mỗi công thức bị lồng hai lớp trong phần dành cho trình đọc màn hình.
window.MathJax = {
  tex: { inlineMath: [["\\(", "\\)"]], displayMath: [["\\[", "\\]"]], processEscapes: true, processEnvironments: true },
  chtml: { mtextInheritFont: true }, // chữ tiếng Việt trong \text dùng font của trang
  options: { ignoreHtmlClass: ".*|", processHtmlClass: "arithmatex" }
};
