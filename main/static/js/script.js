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

    const audienceForm = document.getElementById('audienceForm');
    const audienceSuccess = document.getElementById('audienceSuccess');
    const audienceFull = document.getElementById('audienceFull');
    const audienceError = document.getElementById('audienceError');
    const audienceRemaining = document.getElementById('audienceRemaining');
    const audienceCap = document.getElementById('audienceCapacity');

    if (audienceForm) {
        const audienceBtnText = audienceForm.querySelector('.audience-btn-text');
        const audienceBtnLoader = audienceForm.querySelector('.audience-btn-loader');
        const audienceFileInput = document.getElementById('audience_student_card');
        const audienceFileName = document.getElementById('audienceFileName');

        if (audienceFileInput && audienceFileName) {
            audienceFileInput.addEventListener('change', () => {
                audienceFileName.textContent = audienceFileInput.files.length
                    ? audienceFileInput.files[0].name
                    : 'فایلی انتخاب نشده است';
            });
        }

        audienceForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            if (!audienceForm.checkValidity()) {
                audienceForm.reportValidity();
                return;
            }

            audienceError.hidden = true;
            audienceBtnText.style.display = 'none';
            audienceBtnLoader.style.display = 'inline-flex';

            const formData = new FormData(audienceForm);

            try {
                const response = await fetch('/audience-register', {
                    method: 'POST',
                    body: formData
                });
                const data = await response.json();

                if (response.ok) {
                    audienceRemaining.textContent = data.remaining;
                    audienceCap.dataset.remaining = data.remaining;
                    audienceForm.reset();
                    if (audienceFileName) {
                        audienceFileName.textContent = 'فایلی انتخاب نشده است';
                    }
                    audienceSuccess.hidden = false;

                    if (data.remaining <= 0) {
                        audienceForm.hidden = true;
                        audienceFull.hidden = false;
                    }

                    setTimeout(() => {
                        audienceSuccess.hidden = true;
                    }, 5000);
                } else {
                    audienceError.textContent = data.message || 'خطا در ثبت اطلاعات. لطفاً دوباره تلاش کنید.';
                    audienceError.hidden = false;
                }
            } catch (error) {
                console.error('Error:', error);
                audienceError.textContent = 'خطا در ارتباط با سرور. لطفاً دوباره تلاش کنید.';
                audienceError.hidden = false;
            } finally {
                audienceBtnText.style.display = 'inline';
                audienceBtnLoader.style.display = 'none';
            }
        });
    }
})