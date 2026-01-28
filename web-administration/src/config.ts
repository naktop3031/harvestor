
let Application: any;

try {
    Application = await import('../application-user.ts');
} catch (error: any) {
    if (error.code === 'MODULE_NOT_FOUND') {
        Application = await import('../application.ts');
    } else {
        throw error;
    }
}

export default class Config {
    static VITE_BACKEND_ADDRESS = import.meta.env.VITE_BACKEND_ADDRESS || 'http://localhost:3000/'
    static backendUrl = import.meta.env.VITE_BACKEND_ADDRESS || 'http://localhost:8000/' // slash / must be at the end
    static breakpoints = {
        xs: 0,
        sm: 576,
        md: 768,
        lg: 992,
        xl: 1200,
    }

    static keycloakConfig = {
        realm: 'harvestor',
        clientId: 'web',
        url: 'https://auth.debug.mm.spatialhub.cz/auth',
    }

    // MAP
    static mapCenterCoordinates = [16.04247, 48.854]
    static mapZoom = 14
    static bingKey = 'An6FVqRT1hi7n88LojLHfQ5TK57y0LCM6kurLYSDif8zGgb2JI2US3vp71-HX6Qz'

    static secret = Application ? Application : null;

}