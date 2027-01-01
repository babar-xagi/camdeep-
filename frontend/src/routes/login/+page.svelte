<script lang="ts">
	import { login } from '#lib/auth';

	let username = $state('');
	let password = $state('');
	let error = $state('');

	async function submit(event: Event) {
		event.preventDefault();
		error = '';
		try {
			await login(username, password);
			window.location.href = '/profile';
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to log in.';
		}
	}
</script>

<section class="page page-auth">
	<p class="eyebrow">Account</p>
	<h1 class="mt-4 text-5xl">Log in</h1>
	<form class="card mt-8 space-y-4 p-6" onsubmit={submit}>
		<input class="field" placeholder="Username" bind:value={username} required />
		<input class="field" placeholder="Password" type="password" bind:value={password} required />
		<button class="btn btn-primary w-full">Log in</button>
		{#if error}<p class="text-red-700">{error}</p>{/if}
	</form>
	<p class="mt-4 text-sm">No account? <a class="ml-1 font-semibold text-blue" href="/register">Create one</a></p>
</section>
