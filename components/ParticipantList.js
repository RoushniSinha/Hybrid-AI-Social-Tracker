import React, { useState, useEffect, useRef } from 'react';
import './ParticipantList.css';

const ParticipantList = ({ participants }) => {
  const [imageLoading, setImageLoading] = useState([]);
  const imageRefs = useRef([]);

  useEffect(() => {
    setImageLoading(participants.map(() => true));
    imageRefs.current = participants.map(() => null);
  }, [participants]);

  const handleImageLoad = (index) => {
    setImageLoading(prev => {
      const newLoading = [...prev];
      newLoading[index] = false;
      return newLoading;
    });
  };

  const handleImageError = (index) => {
    setImageLoading(prev => {
      const newLoading = [...prev];
      newLoading[index] = false;
      return newLoading;
    });
  };

  const setImageRef = (el, index) => {
    imageRefs.current[index] = el;
    if (el) {
      // Check immediately if already loaded
      if (el.complete && el.naturalHeight !== 0) {
        handleImageLoad(index);
      } else {
        // Set up multiple checks for reliability
        const checkLoaded = () => {
          if (el.complete && el.naturalHeight !== 0 && imageLoading[index]) {
            handleImageLoad(index);
          }
        };

        // Check after a short delay
        setTimeout(checkLoaded, 50);
        // Check after a longer delay as fallback
        setTimeout(checkLoaded, 200);
        // Check after even longer delay
        setTimeout(checkLoaded, 500);
      }
    }
  };

  return (
    <div className="participant-list">
      {participants.map((participant, index) => (
        <div key={index} className="participant-item">
          {imageLoading[index] !== false && (
            <div className="shimmer">
              <div className="shimmer-line"></div>
              <div className="shimmer-line short"></div>
              <div className="shimmer-circle"></div>
            </div>
          )}
          <img
            ref={(el) => setImageRef(el, index)}
            src={participant.image}
            alt={participant.name}
            onLoad={() => handleImageLoad(index)}
            onError={() => handleImageError(index)}
            style={{ display: imageLoading[index] ? 'none' : 'block' }}
          />
          <div className="participant-info">
            <h3>{participant.name}</h3>
            <p>{participant.role}</p>
          </div>
        </div>
      ))}
    </div>
  );
};

export default ParticipantList;
