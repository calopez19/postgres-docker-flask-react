import React, { useEffect, useState } from 'react';
import { VictoryBar, VictoryChart, VictoryAxis, VictoryTheme, VictoryTooltip } from 'victory';

const DashboardGastos = () => {
  const [data, setData] = useState([]);
  const usuarioId = 1; // El ID que insertamos en DBeaver

  useEffect(() => {
    // Cambia el puerto según tu API: 8000 (FastAPI) o 5000 (Flask)
    fetch(`http://127.0.0.1:5000/api/reporte-gastos/${usuarioId}`)
      .then(response => response.json())
      .then(datosRecibidos => {
        setData(datosRecibidos);
      })
      .catch(error => console.error("Error cargando datos:", error));
  }, []);

  return (
    <div style={{ width: '500px', margin: '0 auto' }}>
      <h2>Mi Gasto por Categoría</h2>
      <VictoryChart
        theme={VictoryTheme.material}
        domainPadding={20}
      >
        <VictoryAxis
          tickValues={data.map(d => d.x)}
          tickFormat={data.map(d => d.x)}
        />
        <VictoryAxis
          dependentAxis
          tickFormat={(x) => `$${x}`}
        />
        <VictoryBar
          data={data}
          labels={({ datum }) => `$${datum.y}`}
          labelComponent={<VictoryTooltip />}
          style={{ data: { fill: "#c43a31" } }}
        />
      </VictoryChart>
    </div>
  );
};

export default DashboardGastos;