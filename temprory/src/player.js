import * as THREE from 'https://unpkg.com/three@0.160.0/build/three.module.js';

export function createPlayer(scene) {
  const geo = new THREE.BoxGeometry(1, 2, 1);
  const mat = new THREE.MeshStandardMaterial({ color: 0x00aaff });
  const player = new THREE.Mesh(geo, mat);
  player.position.set(0, 1, 0);
  scene.add(player);
  return player;
}