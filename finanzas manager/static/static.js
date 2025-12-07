// Configuración global de Chart.js
Chart.defaults.font.family = "'Inter', sans-serif";
Chart.defaults.color = '#64748b';

// --- UTILIDADES DE localStorage ---
const STORAGE_KEY = 'transacciones_finanzas';

function getTransactions() {
    try {
        return JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]');
    } catch (e) {
        return [];
    }
}

function saveTransactions(arr) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(arr));
}

function formatMoney(v) {
    return Number(v).toFixed(2);
}

// --- RENDERIZADO DE TABLA Y RESÚMENES ---
function renderTransactions() {
    const tbody = document.querySelector('table tbody');
    const trans = getTransactions().slice().reverse(); // mostrar más recientes arriba

    if (!trans.length) {
        tbody.innerHTML = '<tr><td colspan="5" class="text-center">No hay transacciones registradas.</td></tr>';
    } else {
        tbody.innerHTML = trans.map(t => `
            <tr class="row-${t.tipo}">
                <td>${t.fecha}</td>
                <td><span class="badge ${t.tipo}">${t.tipo.charAt(0).toUpperCase() + t.tipo.slice(1)}</span></td>
                <td>${t.categoria}</td>
                <td>${t.descripcion || ''}</td>
                <td class="text-right font-bold">${t.tipo === 'ingreso' ? '+' : '-'} S/. ${formatMoney(t.monto)}</td>
            </tr>
        `).join('');
    }

    // Totales
    const totals = getTransactions().reduce((acc, t) => {
        if (t.tipo === 'ingreso') acc.ingresos += Number(t.monto) || 0;
        else acc.gastos += Number(t.monto) || 0;
        return acc;
    }, {ingresos: 0, gastos: 0});

    const balance = totals.ingresos - totals.gastos;
    document.getElementById('ingresos_total').dataset.value = totals.ingresos;
    document.getElementById('ingresos_total').querySelector('.amount')?.textContent = `S/. ${formatMoney(totals.ingresos)}`;
    document.getElementById('gastos_total').dataset.value = totals.gastos;
    document.getElementById('gastos_total').querySelector('.amount')?.textContent = `S/. ${formatMoney(totals.gastos)}`;
    document.querySelector('.summary-card.balance .amount').textContent = `S/. ${formatMoney(balance)}`;

    updateCharts();
}

// --- GRÁFICOS ---
let lineChart = null;
let pieChart = null;

function buildChartDataFromTransactions() {
    const trans = getTransactions().slice().sort((a,b) => (a.fecha > b.fecha) ? 1 : -1);
    const byDate = {};
    trans.forEach(t => {
        byDate[t.fecha] = (byDate[t.fecha] || 0) + (t.tipo === 'ingreso' ? Number(t.monto) : -Number(t.monto));
    });

    const fechas = Object.keys(byDate).sort();
    const balances = [];
    let acumulado = 0;
    fechas.forEach(f => { acumulado += byDate[f]; balances.push(acumulado); });

    const totals = trans.reduce((acc,t) => {
        if (t.tipo === 'ingreso') acc.ingresos += Number(t.monto);
        else acc.gastos += Number(t.monto);
        return acc;
    }, {ingresos:0, gastos:0});

    return {fechas, balances, ingresos: totals.ingresos, gastos: totals.gastos};
}

function updateCharts() {
    const data = buildChartDataFromTransactions();

    // Line chart
    const ctx = document.getElementById('grafico').getContext('2d');
    const gradient = ctx.createLinearGradient(0, 0, 0, 400);
    gradient.addColorStop(0, 'rgba(37, 99, 235, 0.5)');
    gradient.addColorStop(1, 'rgba(37, 99, 235, 0.0)');

    if (lineChart) lineChart.destroy();
    lineChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.fechas,
            datasets: [{
                label: 'Balance acumulado',
                data: data.balances,
                borderColor: '#2563eb',
                backgroundColor: gradient,
                borderWidth: 2,
                pointBackgroundColor: '#ffffff',
                pointBorderColor: '#2563eb',
                pointRadius: 4,
                pointHoverRadius: 6,
                fill: true,
                tension: 0.4
            }]
        },
        options: {responsive:true, maintainAspectRatio:false, plugins:{legend:{display:false}}}
    });

    // Pie chart
    const pieCtx = document.getElementById('grafico_pastel');
    if (pieChart) pieChart.destroy();
    pieChart = new Chart(pieCtx, {
        type: 'doughnut',
        data: {
            labels: ['Ingresos','Gastos'],
            datasets: [{data: [data.ingresos, Math.abs(data.gastos)], backgroundColor:['#10b981','#ef4444'], borderWidth:0}]
        },
        options: {responsive:true, maintainAspectRatio:false, cutout:'70%'}
    });
}

// --- FORM HANDLING (cliente) ---
document.addEventListener('DOMContentLoaded', () => {
    // Interceptar envío del formulario y almacenar en localStorage
    const form = document.querySelector('.transaction-form');
    if (form) {
        form.addEventListener('submit', e => {
            e.preventDefault();
            const fd = new FormData(form);
            const tx = {
                tipo: fd.get('tipo') || 'ingreso',
                monto: parseFloat(fd.get('monto') || 0),
                categoria: fd.get('categoria') || 'General',
                descripcion: fd.get('descripcion') || '',
                fecha: fd.get('fecha') || new Date().toISOString().slice(0,10)
            };

            const arr = getTransactions();
            arr.push(tx);
            saveTransactions(arr);
            renderTransactions();
            form.reset();
            document.getElementById('fecha').valueAsDate = new Date();
        });
    }

    // Inicializar fecha
    const fechaInput = document.getElementById('fecha');
    if (fechaInput) fechaInput.valueAsDate = new Date();

    // Render inicial
    renderTransactions();
});
