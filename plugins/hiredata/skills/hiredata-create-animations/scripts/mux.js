// Minimal MP4 (faststart) writer for one H.264 track. samples: [{data:Buffer,key:bool}], constant frame rate.
const u32 = n => { const b = Buffer.alloc(4); b.writeUInt32BE(n >>> 0); return b; };
const u16 = n => { const b = Buffer.alloc(2); b.writeUInt16BE(n); return b; };
const box = (type, ...p) => { const body = Buffer.concat(p.flat()); return Buffer.concat([u32(body.length + 8), Buffer.from(type), body]); };
const full = (type, v, f, ...p) => box(type, Buffer.from([v, f >> 16 & 255, f >> 8 & 255, f & 255]), ...p);
const Z = n => Buffer.alloc(n);
const matrix = Buffer.concat([u32(0x10000), u32(0), u32(0), u32(0), u32(0x10000), u32(0), u32(0), u32(0), u32(0x40000000)]);
module.exports = function mux({ w, h, fps, avcC, samples }) {
  const ts = fps * 1000, dur = 1000, total = samples.length * dur;
  const sizes = samples.map(s => s.data.length);
  const build = mdatOff => {
    const stsd = full('stsd', 0, 0, u32(1), box('avc1', Z(6), u16(1), Z(16), u16(w), u16(h), u32(0x480000), u32(0x480000), u32(0), u16(1), Z(32), u16(0x18), u16(0xffff), box('avcC', avcC)));
    const stts = full('stts', 0, 0, u32(1), u32(samples.length), u32(dur));
    const keys = samples.map((s, i) => s.key ? i + 1 : 0).filter(Boolean);
    const stss = full('stss', 0, 0, u32(keys.length), ...keys.map(u32));
    const stsc = full('stsc', 0, 0, u32(1), u32(1), u32(samples.length), u32(1));
    const stsz = full('stsz', 0, 0, u32(0), u32(samples.length), ...sizes.map(u32));
    const stco = full('stco', 0, 0, u32(1), u32(mdatOff + 8));
    const stbl = box('stbl', stsd, stts, stss, stsc, stsz, stco);
    const minf = box('minf', full('vmhd', 0, 1, Z(8)), box('dinf', full('dref', 0, 0, u32(1), full('url ', 0, 1))), stbl);
    const mdia = box('mdia', full('mdhd', 0, 0, u32(0), u32(0), u32(ts), u32(total), u16(0x55c4), u16(0)), full('hdlr', 0, 0, u32(0), Buffer.from('vide'), Z(12), Buffer.from('VideoHandler\0')), minf);
    const tkhd = full('tkhd', 0, 3, u32(0), u32(0), u32(1), u32(0), u32(total), Z(8), u16(0), u16(0), u16(0), u16(0), matrix, u32(w << 16), u32(h << 16));
    const mvhd = full('mvhd', 0, 0, u32(0), u32(0), u32(ts), u32(total), u32(0x10000), u16(0x100), Z(10), matrix, Z(24), u32(2));
    return box('moov', mvhd, box('trak', tkhd, mdia));
  };
  const ftyp = box('ftyp', Buffer.from('isom'), u32(512), Buffer.from('isomiso2avc1mp41'));
  const moov0 = build(0); const moov = build(ftyp.length + moov0.length);
  const data = Buffer.concat(samples.map(s => s.data));
  return Buffer.concat([ftyp, moov, u32(data.length + 8), Buffer.from('mdat'), data]);
};
