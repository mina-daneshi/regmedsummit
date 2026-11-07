document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('registerModal');
const openBtn = document.getElementById('openRegisterModal');
const openBtnBottom = document.getElementById('openRegisterModalBottom');
const closeBtn = document.getElementById('closeModal');
const form = document.getElementById('registerForm');
const successMsg = document.getElementById('successMessage');
const btnText = document.querySelector('.btn-text');
const btnLoader = document.querySelector('.btn-loader');

function openModal(event) {
    if (!modal) {
        return;
    }
    event?.preventDefault();
    modal.style.display = 'flex';
    document.body.style.overflow = 'hidden';
}

if (openBtn) {
    openBtn.addEventListener('click', openModal);
}
if (openBtnBottom) {
    openBtnBottom.addEventListener('click', openModal);
}

if (modal && window.location.hash === '#register') {
    openModal();
}

closeBtn.addEventListener('click', () => {
    modal.style.display = 'none';
    document.body.style.overflow = 'auto';
    form.style.display = 'block';
    successMsg.style.display = 'none';
    form.reset();
});

modal.addEventListener('click', (e) => {
    if (e.target === modal) {
        modal.style.display = 'none';
        document.body.style.overflow = 'auto';
        form.style.display = 'block';
        successMsg.style.display = 'none';
        form.reset();
    }
});

form.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline-flex';
    
    const formData = new FormData();
    formData.append('full_name', document.getElementById('full_name').value);
    formData.append('phone_number', document.getElementById('field').value);
    formData.append('field', document.getElementById('phone_number').value);
    formData.append('degree', document.getElementById('degree').value);
    formData.append('document', document.getElementById('document').files[0]);
    try {
        const response = await fetch('/reserve', {
            method: 'POST',
            body: formData
        });

        if (response.ok) {
            form.style.display = 'none';
            successMsg.style.display = 'flex';
            setTimeout(() => {
                modal.style.display = 'none';
                document.body.style.overflow = 'auto';
                form.style.display = 'block';
                successMsg.style.display = 'none';
                form.reset();
            }, 3000);
        } else {
            data = await response.json()
            alert(data.message);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('خطا در ارتباط با سرور. لطفاً دوباره تلاش کنید.');
    } finally {
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
});
})