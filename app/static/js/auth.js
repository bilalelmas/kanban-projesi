// --- Hata/Başarı mesajlarını göstermek için genel fonksiyon (Day 17'den) ---
function showAlert(message, type = 'danger') {
    const placeholder = document.getElementById('alert-placeholder');
    if (!placeholder) {
        // Placeholder yoksa eski usul alert'e geri dön
        alert(message);
        return;
    }
    const wrapper = document.createElement('div');
    wrapper.innerHTML = [
        `<div class="alert alert-${type} alert-dismissible fade show" role="alert">`,
        `   <div>${message}</div>`,
        '   <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>',
        '</div>'
    ].join('');

    // Önceki uyarıları temizle
    placeholder.innerHTML = '';
    placeholder.append(wrapper);

    // Belirli bir süre sonra bildirimi otomatik kapat
    setTimeout(() => {
        if (wrapper) {
            wrapper.querySelector('.btn-close')?.click();
        }
    }, 4000);
}


// --- DOMContentLoaded olayı, tüm sayfa yüklendiğinde çalışır ---
document.addEventListener('DOMContentLoaded', () => {
    const registerForm = document.getElementById('register-form');
    const loginForm = document.getElementById('login-form');

    // --- KAYIT FORMU İŞLEMLERİ ---
    if (registerForm) {
        registerForm.addEventListener('submit', async (event) => {
            event.preventDefault();
            showSpinner();

            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;

            try {
                const response = await fetch('/api/register', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ eposta: email, sifre: password }),
                });
                const data = await response.json();

                if (response.ok) {
                    // DÜZELTME 1: Başarılı kayıt sonrası uyarı ve gecikmeli yönlendirme
                    showAlert('Kayıt başarılı! Giriş sayfasına yönlendiriliyorsunuz...', 'success');
                    setTimeout(() => {
                        window.location.href = '/login';
                    }, 2000); // 2 saniye bekle
                } else {
                    showAlert(data.message || 'Bir hata oluştu.');
                }
            } catch (error) {
                showAlert('Sunucuya bağlanırken bir hata oluştu.');
            } finally {
                hideSpinner();
            }
        });
    }

    // --- GİRİŞ FORMU İŞLEMLERİ ---
    if (loginForm) {
        loginForm.addEventListener('submit', async (event) => {
            event.preventDefault();
            showSpinner();

            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;

            try {
                const response = await fetch('/api/login', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ eposta: email, sifre: password }),
                });
                const data = await response.json();

                if (response.ok) {
                    localStorage.setItem('token', data.token);
                    // DÜZELTME 2: Yönlendirme adresi /dashboard olarak güncellendi.
                    window.location.href = '/dashboard';
                } else {
                    showAlert(data.message || 'Bir hata oluştu.');
                }
            } catch (error) {
                showAlert('Sunucuya bağlanırken bir hata oluştu.');
            } finally {
                hideSpinner();
            }
        });
    }
});
