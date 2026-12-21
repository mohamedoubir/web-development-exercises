 new Chart(document.getElementById("myChart"), {
         type: "line",

         data: {
           labels: ["Jan", "Feb", "Mar", "Apr", "May"],
           datasets: [
             {
            label: "Sales",
               data: [10, 20, 15, 30, 25],
           },
          ],
         },
       });


new Chart(document.getElementById('doughnutChart'), {
      type: 'doughnut',

      data: {
        labels: ['Red', 'Blue', 'Yellow'],

        datasets: [{
          data: [30, 50, 20],

          backgroundColor: [
            'red',
            'blue',
            'yellow'
          ]
        }]
      },

      options: {
        responsive: true,
        maintainAspectRatio: false
      }
    });



