class konde10:
    def __init__(self):
        self.nom = "konde"
        self.version = 10
    
    def hacher(self, message):
        if isinstance(message, str):
            message = message.encode('utf-8')
        
        h0 = 0x6a09e667
        h1 = 0xbb67ae85
        h2 = 0x3c6ef372
        h3 = 0xa54ff53a
        
        sel = b'konde2026'
        message = message + sel

        length = len(message) * 8  
        message += b'\x80' 
        
        while (len(message) * 8) % 512 != 448:
            message += b'\x00'
        
        message += length.to_bytes(8, 'big')
        
        for i in range(0, len(message), 64):
            bloc = message[i:i+64]
            mots = [int.from_bytes(bloc[j:j+4], 'big') for j in range(0, 64, 4)]
            
            for j in range(16, 64):
                mot = mots[j-15] ^ mots[j-2] ^ mots[j-7] ^ mots[j-16]
                mots.append(mot)
            
            a, b, c, d = h0, h1, h2, h3
      
            for j in range(64):
                f = ((a & b) | (~a & c)) ^ ((d * (j + 1)) & 0xFFFFFFFF)
                temp = (d + f + mots[j]) & 0xFFFFFFFF
                d = c
                c = b
                b = a
                a = (a + temp) & 0xFFFFFFFF
            
            h0 = (h0 + a) & 0xFFFFFFFF
            h1 = (h1 + b) & 0xFFFFFFFF
            h2 = (h2 + c) & 0xFFFFFFFF
            h3 = (h3 + d) & 0xFFFFFFFF

        hash_final = (h0 << 96) | (h1 << 64) | (h2 << 32) | h3
        return hex(hash_final)[2:].zfill(32)

#Création l'instance et test
hachage_konde = konde10()

#Test de mon message
print(hachage_konde.hacher("bonjour"))
