import 'reflect-metadata';
import 'dotenv/config';

import { DataSource } from 'typeorm';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const currentDir = dirname(
  fileURLToPath(import.meta.url),
);

export const AppDataSource = new DataSource({
  type: 'postgres',

  host: process.env.DB_HOST ?? 'localhost',

  port: Number(process.env.DB_PORT ?? 5433),

  username: process.env.DB_USERNAME,

  password: process.env.DB_PASSWORD,

  database: process.env.DB_DATABASE,

  entities: [
    join(currentDir, '../**/*.entity.{ts,js}'),
  ],

  migrations: [
    join(currentDir, 'migrations/*.{ts,js}'),
  ],

  synchronize: false,

  migrationsRun: false,

  logging: process.env.NODE_ENV === 'development',
});