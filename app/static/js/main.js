const spinner = document.getElementById('loading-spinner');
const showSpinner = () => { if (spinner) spinner.style.display = 'flex'; };
const hideSpinner = () => { if (spinner) spinner.style.display = 'none'; };

// Global kullanım için window'a ekleyelim
window.showSpinner = showSpinner;
window.hideSpinner = hideSpinner;

// Nav görünürlüğü ve çıkış butonu
document.addEventListener('DOMContentLoaded', () => {
  const logoutBtn = document.getElementById('logout-btn');
  const navLoggedIn = document.getElementById('nav-logged-in');
  const navLoggedOut = document.getElementById('nav-logged-out');

  const token = localStorage.getItem('token');
  if (navLoggedIn && navLoggedOut) {
    if (token) {
      navLoggedIn.style.display = '';
      navLoggedOut.style.display = 'none';
    } else {
      navLoggedIn.style.display = 'none';
      navLoggedOut.style.display = '';
    }
  }

  if (logoutBtn) {
    logoutBtn.addEventListener('click', (e) => {
      e.preventDefault();
      localStorage.removeItem('token');
      if (typeof showAlert === 'function') {
        showAlert('Çıkış yapıldı.', 'success');
      }
      window.location.href = '/login';
    });
  }
});

