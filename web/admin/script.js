

// DARK / LIGHT MODE

const themeToggle = document.getElementById('themeToggle');
const sideTheme = document.getElementById('sideTheme');
const themeLabel = document.getElementById('themeLabel');

function toggleTheme() {
  document.body.classList.toggle('dark');

  const dark = document.body.classList.contains('dark');

  themeLabel.textContent = dark ? 'Dark Mood' : 'Light Mood';

  sideTheme.innerHTML = `
    <span>${dark ? '☾' : '☼'}</span>
    ${dark ? 'Dark mode' : 'Light mode'}
    <i class="switch"></i>
  `;
}

themeToggle.addEventListener('click', toggleTheme);
sideTheme.addEventListener('click', toggleTheme);


// SEARCH ORDERS

const searchInput = document.getElementById('searchInput');

searchInput.addEventListener('input', () => {

  const query = searchInput.value
    .trim()
    .toLocaleLowerCase();

  document.querySelectorAll('#ordersTable tbody tr')
    .forEach(row => {

      row.hidden = !row.textContent
        .toLocaleLowerCase()
        .includes(query);

    });

});


// SIDEBAR ACTIVE MENU

document.querySelectorAll('.nav-link').forEach(link => {

  link.addEventListener('click', () => {

    document.querySelectorAll('.nav-link')
      .forEach(item => item.classList.remove('active'));

    link.classList.add('active');

  });

});


// SALES CHART

const chartCanvas = document.getElementById('salesChart');

if (chartCanvas && window.Chart) {

  new Chart(chartCanvas, {

    type: 'line',

    data: {

      labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'June'],

      datasets: [

        {
          label: 'Revenues',

          data: [68, 34, 48, 62, 42, 55],

          borderColor: '#dc6caa',

          backgroundColor: 'rgba(220,108,170,.20)',

          fill: true,

          tension: .42,

          borderWidth: 2,

          pointRadius: 0
        },

        {
          label: 'Food',

          data: [38, 48, 44, 66, 54, 60],

          borderColor: '#eea16c',

          backgroundColor: 'rgba(238,161,108,.18)',

          fill: true,

          tension: .42,

          borderWidth: 2,

          pointRadius: 0
        }

      ]

    },

    options: {

      responsive: true,

      maintainAspectRatio: false,

      plugins: {

        legend: {
          display: false
        },

        tooltip: {
          backgroundColor: '#4b3b40',
          padding: 9
        }

      },

      scales: {

        x: {
          grid: {
            display: false
          },

          ticks: {
            color: '#a18e87',
            font: {
              size: 9
            }
          },

          border: {
            display: false
          }
        },

        y: {
          min: 0,
          max: 100,

          ticks: {
            stepSize: 25,
            color: '#b59da1',
            font: {
              size: 8
            }
          },

          grid: {
            color: 'rgba(190,150,140,.18)'
          },

          border: {
            display: false
          }
        }

      }

    }

  });

}
