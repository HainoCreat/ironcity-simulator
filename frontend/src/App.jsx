import { useState, useEffect } from 'react';

const API = 'http://127.0.0.1:8000/cities/';

function App() {
  const [cities, setCities] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch(API)
      .then((res) => res.json())
      .then((data) => {
        setCities(data);
        setLoading(false);
      });
  }, []);

  if (loading) 
    {
      return <p>Загрузка...</p>;
    }

  return (
    <ul>
      {cities.map((city) => (
        <li key={city.id}>{city.title} - {city.energy}</li>
      ))}
    </ul>
  );
}

export default App;