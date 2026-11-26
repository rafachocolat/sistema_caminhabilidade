document.addEventListener('DOMContentLoaded', function () {
  const mapElement = document.getElementById('mapa-leaflet');
  if (!mapElement) return;

  // Coordenadas padrão (ex: Maceió / Centro Urbano, configurável)
  const defaultLat = -9.6658;
  const defaultLng = -35.7350;
  const defaultZoom = 15;

  let map;
  try {
    if (typeof L !== 'undefined') {
      map = L.map('mapa-leaflet', {
        zoomControl: true,
        attributionControl: true
      }).setView([defaultLat, defaultLng], defaultZoom);

      L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '&copy; OpenStreetMap'
      }).addTo(map);

      // Traçado ilustrativo de trajeto a pé acessível (como no protótipo Figma Imagem 4)
      const rotaAcessivel = [
        [-9.6668, -35.7380],
        [-9.6660, -35.7365],
        [-9.6654, -35.7345],
        [-9.6642, -35.7325],
        [-9.6635, -35.7310]
      ];

      L.polyline(rotaAcessivel, {
        color: '#0D4739',
        weight: 5,
        opacity: 0.9,
        dashArray: '6, 8',
        lineCap: 'round'
      }).addTo(map);

      // Carregar marcadores passados no elemento ou via API
      const marcadoresData = mapElement.getAttribute('data-marcadores');
      let marcadores = [];
      if (marcadoresData) {
        try {
          marcadores = JSON.parse(marcadoresData);
        } catch (e) {
          console.error('Erro ao ler marcadores JSON:', e);
        }
      }

      marcadores.forEach(function (m) {
        const markerColor = m.cor || '#0D4739';
        const markerHtml = `
          <div style="background-color: ${markerColor}; width: 28px; height: 28px; border-radius: 50%; border: 3px solid #ffffff; box-shadow: 0 2px 6px rgba(0,0,0,0.3); display: flex; align-items: center; justify-content: center; color: #ffffff; font-size: 14px;">
            ${m.tipo_item === 'alerta' ? '⚠' : '●'}
          </div>
        `;

        const customIcon = L.divIcon({
          html: markerHtml,
          className: 'custom-div-icon',
          iconSize: [28, 28],
          iconAnchor: [14, 14]
        });

        const popupContent = `
          <div style="font-family: inherit; min-width: 180px;">
            <strong style="color: #0A2B23; font-size: 14px; display: block;">${m.titulo}</strong>
            <span style="color: #5B7065; font-size: 12px; display: block; margin-bottom: 4px;">${m.subtitulo}</span>
            <span style="font-size: 11px; font-weight: bold; color: ${markerColor}; display: block; margin-bottom: 6px;">${m.situacao} · ${m.idade}</span>
            ${m.url_detalhe ? `<a href="${m.url_detalhe}" style="color: #0D4739; font-weight: bold; font-size: 12px; text-decoration: underline;">Ver detalhes &rarr;</a>` : ''}
          </div>
        `;

        L.marker([m.latitude, m.longitude], { icon: customIcon })
          .addTo(map)
          .bindPopup(popupContent);
      });

      // Botão voluntário de geolocalização com consentimento (RF004 / RS004)
      const btnGeo = document.getElementById('btn-localizacao-usuario');
      if (btnGeo) {
        btnGeo.addEventListener('click', function () {
          if ('geolocation' in navigator) {
            btnGeo.innerText = 'Localizando...';
            navigator.geolocation.getCurrentPosition(
              function (pos) {
                const userLat = pos.coords.latitude;
                const userLng = pos.coords.longitude;
                map.setView([userLat, userLng], 16);

                L.circleMarker([userLat, userLng], {
                  radius: 8,
                  fillColor: '#2563EB',
                  color: '#ffffff',
                  weight: 3,
                  opacity: 1,
                  fillOpacity: 0.9
                }).addTo(map).bindPopup('<strong>Você está aqui</strong>').openPopup();

                btnGeo.innerText = 'Minha Localização';
              },
              function (err) {
                alert('Não foi possível obter a sua localização. Verifique as permissões do navegador.');
                btnGeo.innerText = 'Minha Localização';
              },
              { timeout: 7000 }
            );
          } else {
            alert('Geolocalização não é suportada pelo seu navegador.');
          }
        });
      }
    } else {
      // Fallback gracioso se Leaflet não estiver carregado (RNF008)
      mapElement.innerHTML = `
        <div style="display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100%; padding: 24px; text-align: center; background: #EEF7F4; color: #0D4739;">
          <p style="font-weight: bold; margin-bottom: 8px;">Modo de visualização offline ou sem script externo</p>
          <p style="font-size: 13px; color: #5B7065;">Os alertas e pontos de apoio permanecem disponíveis na lista detalhada logo abaixo.</p>
        </div>
      `;
    }
  } catch (err) {
    console.warn('Erro ao inicializar mapa:', err);
    mapElement.innerHTML = '<div style="padding: 20px; text-align: center; color: #5B7065;">Visualização gráfica de mapa indisponível no momento. Consulte a lista abaixo.</div>';
  }
});
