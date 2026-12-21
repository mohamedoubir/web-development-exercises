const btntoggle = document.querySelector('#btn-toggle');
const btnadd = document.querySelector('#btn-add');
const btnremove = document.querySelector('#btn-remove');
const btntogglehidden = document.querySelector('#btn-toggle-hidden');
const btnlarge = document.querySelector('#btn-large');

const box = document.querySelector('#box');

btntoggle.addEventListener('click', () => {
    box.classList.toggle('active');
});

btnadd.addEventListener('click', () => {
    box.classList.add('highlight');
});

btnremove.addEventListener('click', () => {
    box.classList.remove('highlight');
});

btntogglehidden.addEventListener('click', () => {
    box.classList.toggle('hidden');
});

btnlarge.addEventListener('click', () => {
    box.classList.toggle('large');
});